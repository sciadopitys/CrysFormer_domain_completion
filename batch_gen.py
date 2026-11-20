
import torch 
import torch.fft
import torch.cuda

import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"

import random

# shuffle indices within a specified range of a list
def shuffle_slice(a, start, stop):
    i = start
    while (i < (stop-1)):
        idx = random.randrange(i, stop)
        a[i], a[idx] = a[idx], a[i]
        i += 1


def create_batches():
    
    # read in sorted list of training set example ids
    with open("train_domain_new.txt") as myfile1: 
        trainlist = myfile1.readlines()
    trainlist  = [x.rstrip() for x in trainlist]

    # read in list of indices separating training examples of different tensor dimensions 
    with open("size_indices_domain_new.txt") as myfile: 
        sindices = myfile.readlines()
    sindices  = [x.rstrip() for x in sindices]
    
    # shuffle examples within tensor dimension bins
    for i in range(len(sindices) - 1):
        start = int(sindices[i])
        end = int(sindices[i+1])
        shuffle_slice(trainlist, start, end)
        
    # read in list of indices defining pre-accumulation training batches
    with open("training_indices_domain_new.txt") as myfile2: 
        indices = myfile2.readlines()
    indices  = [x.rstrip() for x in indices]
    
    # create each training batch
    for i in range(len(indices) - 1):
        start = int(indices[i])
        end = int(indices[i+1])
        xlist = []
        pslist = []
        ylist = []
        start_id1 = trainlist[start]
        start_id_split = start_id1.split("_")
        start_id = "_".join(start_id_split[:8])
        
        # all examples in a training batch have the same symmetry and scale
        sym = start_id_split[5]
        new_scale = torch.load('scales_domain/' + start_id + '_scale.pt')
        
        for j in range(start, end):
        
            id1 = trainlist[j]
            id_split = id1.split("_")
            id = "_".join(id_split[:6])
            if len(id_split) == 9:
                id_full = "_".join(id_split[:8])
                orig = True
            else:
                id_full = id1
                orig = False
            
            # load in Patterson map
            if orig:
                new_x = torch.load('8_patterson_pt_scaled_domain_' + sym + '/' + id + '_orig_patterson.pt')
            else:
                new_x = torch.load('8_patterson_pt_scaled_domain_' + sym + '/' + id + '_patterson.pt')
            new_x = torch.unsqueeze(new_x, 0)
            
            
            # load in AFDB-derived partial structure template
            new_ps = torch.load('ps_alphafold_randdrop_domain_' + sym + '/' + id_full + '_fft.pt')  
            new_ps = torch.unsqueeze(new_ps, 0)
            

            # load in ground truth electron density
            if orig:
                new_y = torch.load('9_electron_density_pt_scaled_domain_' + sym + '/' + id + '_orig_fft.pt')
            else:
                new_y = torch.load('9_electron_density_pt_scaled_domain_' + sym + '/' + id + '_fft.pt')
            new_y = torch.unsqueeze(new_y, 0)
            
            # append to respective lists of tensors
            xlist.append(new_x)
            pslist.append(new_xlist)
            ylist.append(new_y)
            
        # combine corresponding tensors
        data_x = torch.stack(xlist)
        data_ps = torch.stack(pslist)
        data_y = torch.stack(ylist)

        # save tensors defining training batch
        torch.save(data_x, 'batches/train_' + str(i) + '_patterson.pt')  
        torch.save(data_ps, 'patterson_pt_scaled_affine/train_' + str(i) + '_ps.pt')
        torch.save(new_scale, 'patterson_pt_scaled_affine/train_' + str(i) + '_scale.pt')
        torch.save(data_y, 'electron_density_pt_scaled_affine/train_' + str(i) + '.pt')


        