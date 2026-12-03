# Copyright (c) 2020 brainlife.io
#
# This app marks bad segments and channels "by hand" in a MNE/epochs file

# set up environment
import os
import json
import numpy as np
import mne
import helper
import re
import sys


def fail(message):
    """Report an invalid parameter as a warning in product.json and exit with a clean error."""
    print(message, file=sys.stderr)
    with open('product.json', 'w') as product_json:
        json.dump({'brainlife': [{'type': 'warning', 'msg': message}]}, product_json, indent=2)
    sys.exit(1)


# load inputs from config.json
with open('config.json') as config_json:
	config =  helper.convert_parameters_to_None(json.load(config_json))

data_file = config['mne']

epo = mne.read_epochs(data_file,verbose=False, preload=True)

if config['bads']:
    bads = config['bads']
    # accept a comma-separated string (brainlife.io form) or a list of channel names
    if isinstance(bads, str):
        bads = bads.split(',')
    elif not isinstance(bads, list):
        fail("Parameter 'bads' must be a comma-separated string or a list of channel names.")
    # trim leading and trailing spaces
    bads = [str(b).strip() for b in bads]
    # remove empty strings
    bads = [b for b in bads if b != '']
    not_there = [elem for elem in bads if elem not in epo.ch_names]
    if len(not_there) > 0:
        fail("Channels {} mentioned in 'bads' are not present in the data.".format(not_there))

    epo.info['bads'].extend(bads)

nuan = config["annotations"]
if nuan:
    nuan = nuan.split("\n")
    nuan = [re.split("[,;-]",n) for n in nuan]
    # remove trailing spaces from each element of nuan
    for n in nuan:
        for i in range(len(n)):
            n[i] = n[i].strip()

    onset = list()
    duration = list()
    description = list()
    ch_names = list()
    for a in nuan:
        onset.append(a.pop(0))
        duration.append(a.pop(0))
        description.append(a.pop(0))
        ch_names.append(a)
        del a
        not_there = [elem for elem in ch_names[-1] if elem not in epo.ch_names]
        if ch_names[-1] != [] and len(not_there) > 0:
            fail("Channels {} mentioned in 'annotations' are not present in the data.".format(not_there))

    annot = mne.Annotations(onset=onset,  # in seconds
                            duration=duration,
                            description=description,
                            ch_names = ch_names)
    print(annot)

    epo.set_annotations(annot)

epo.save(os.path.join('out_dir','meg-epo.fif'), overwrite=True)
