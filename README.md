# Using crystallographic data to complete single-domain partial structures of up to 150 residues via the CrysFormer hybrid convolution- and transformer-based model

Protein structure determination has been a longstanding problem in structural biology, as the functions that a particular protein performs are greatly informed by its precise folded 3D conformation.
Thus, several experimental methods have been applied to determine the atomic-level 3D structures of proteins, most commonly X-ray crystallography.
Machine learning models have also become widely applied for protein structure prediction.
Therefore, we develop our approach of coupling crystallographic analysis with established ML structure prediction models by leveraging inputs from both domains.
We utilize as inputs Patterson maps, which can be directly calculated from experimental crystallographic data, as well as ''partial structure'' maps extracted from predictions deposited in the AlphaFold Protein Structure Database.
We omit a subset of residues from these partial structures to simulate realistic conditions and real-world challenges in determining new structures.
We feed these into a hybrid 3D convolutional and vision transformer neural network and further use a recycling training process to produce electron density map estimates, which are subsequently processed into complete atomic models via standard crystallographic refinement programs.
We demonstrate the effectiveness of our approach by generating synthetic datasets comprising small protein domains of 50-150 residues extracted from Protein Data Bank entries and placed in up to five crystal space groups.
Our results show that we can successfully complete the regions truncated from the partial structure templates on a test set of examples not present in the training set, as well as on a small set of real-world, single-domain proteins.

This repository will contain the scripts and input files corresponding to an initial training run on dataset DD, introduced in our aforementioned work.
