from moleculekit.molecule import Molecule
from moleculekit.tools.voxeldescriptors import getVoxelDescriptors, viewVoxelFeatures
from moleculekit.tools.atomtyper import prepareProteinForAtomtyping
from moleculekit.smallmol.smallmol import SmallMol
import os
import numpy as np
prot = Molecule(os.path.join('3PTB.pdb'))
slig = SmallMol(os.path.join('benzamidine.mol2'))


prot = prepareProteinForAtomtyping(prot)

# We would suggest visualizing the results with prot.view(guessBonds=False) to show only the bonds
# already stored in the Molecule.

prot_vox, prot_centers, prot_N = getVoxelDescriptors(prot, buffer=1)


print(f'Protein voxel features shape: {prot_vox.shape}')

np.save('protein_voxel_features.npy', prot_vox)

