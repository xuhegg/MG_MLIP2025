#!/usr/bin/env python

from ase.io import vasp
from chgnet.data.dataset import StructureData, get_train_val_test_loader
from chgnet.trainer import Trainer
from chgnet.model.model import CHGNet
from pymatgen.core.structure import Structure
from pymatgen.io.ase import AseAtomsAdaptor
from ase.io import read
import os,random,datetime
import numpy as np
from pymatgen.io.vasp.outputs import Outcar
import pandas as pd

list_of_structures1 = []
list_of_energies1 = []
list_of_forces1 = []
list_of_stresses1 = []

compositions = ['AuCuSi','CaMgAg','CeAlCo','CoTaB','IrNiTa','LaAlCo','MgCuY','MoCoB','PdNiP','PtNiP','TiZrBe']
ratios=['226','244','262','424','442','622']
runs = ['2','3','4','5']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}/"
        for run in runs: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{run}/{step}/OUTCAR")
                try:
                    print(file_path)
                    structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                    pmg_structure = AseAtomsAdaptor.get_structure(structure)
                    list_of_structures1.append(pmg_structure)
                    list_of_energies1.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                    list_of_forces1.append(structure.get_forces())
                    list_of_stresses1.append(-1602.1766208 * structure.get_stress(voigt=False))
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
compositions = ['FeNbB']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}s/2500/"
        for run in runs: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{run}/{step}/OUTCAR")
                try:
                    print(file_path)
                    structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                    pmg_structure = AseAtomsAdaptor.get_structure(structure)
                    list_of_structures1.append(pmg_structure)
                    list_of_energies1.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                    list_of_forces1.append(structure.get_forces())
                    list_of_stresses1.append(-1602.1766208 * structure.get_stress(voigt=False))
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
compositions = ['ZrAlCu']
ratios=['226','244','262','424','442','622']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}/"
        for step in range(0, 40):
            file_path = os.path.join(file_dir, f"{step}/OUTCAR")
            try:
                print(file_path)
                structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                pmg_structure = AseAtomsAdaptor.get_structure(structure)
                list_of_structures1.append(pmg_structure)
                list_of_energies1.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                list_of_forces1.append(structure.get_forces())
                list_of_stresses1.append(-1602.1766208 * structure.get_stress(voigt=False))
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
compositions = ['CaAl','CuHf','CuZr','NiNb','NiTa','PdSi']
ratios=['28','46','64','82']
runs = ['2','3','4','5']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}/"
        for run in runs: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{run}/{step}/OUTCAR")
                try:
                    print(file_path)
                    structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                    pmg_structure = AseAtomsAdaptor.get_structure(structure)
                    list_of_structures1.append(pmg_structure)
                    list_of_energies1.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                    list_of_forces1.append(structure.get_forces())
                    list_of_stresses1.append(-1602.1766208 * structure.get_stress(voigt=False))
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
print(len(list_of_structures1))
print(len(list_of_energies1))
print(len(list_of_forces1))
print(len(list_of_stresses1))

list_of_structures2 = []
list_of_energies2 = []
list_of_forces2 = []
list_of_stresses2 = []

compositions = ['AuCuSi','CaMgAg','CeAlCo','CoTaB','FeNbB','IrNiTa','LaAlCo','MgCuY','MoCoB','PdNiP','PtNiP','TiZrBe']
ratios=['226','244','262','424','442','622']
runs = ['2','3','4','5']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        for scale in scales:
            file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}s/{scale}/"
            for run in runs: 
                for step in range(1, 11):
                    file_path = os.path.join(file_dir, f"{run}/{step}/OUTCAR")
                    try:
                        print(file_path)
                        structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                        pmg_structure = AseAtomsAdaptor.get_structure(structure)
                        list_of_structures2.append(pmg_structure)
                        list_of_energies2.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                        list_of_forces2.append(structure.get_forces())
                        list_of_stresses2.append(-1602.1766208 * structure.get_stress(voigt=False))
                    except Exception as e:
                        print(f"Error processing {file_path}: {e}")
compositions = ['ZrAlCu']
ratios=['226','244','262','424','442','622']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}s/"
        for step in range(0, 160):
            file_path = os.path.join(file_dir, f"{step}/OUTCAR")
            try:
                print(file_path)
                structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                pmg_structure = AseAtomsAdaptor.get_structure(structure)
                list_of_structures2.append(pmg_structure)
                list_of_energies2.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                list_of_forces2.append(structure.get_forces())
                list_of_stresses2.append(-1602.1766208 * structure.get_stress(voigt=False))
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
compositions = ['CaAl','CuHf','CuZr','NiNb','NiTa','PdSi']
ratios=['28','46','64','82']
runs = ['2','3','4','5']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        for scale in scales:
            file_dir = f"/home/gxh/chg/data/{com}/2_cal_{ratio}s/{scale}/"
            for run in runs: 
                for step in range(1, 11):
                    file_path = os.path.join(file_dir, f"{run}/{step}/OUTCAR")
                    try:
                        print(file_path)
                        structure = read(file_path, format='vasp-out', index=0)  # Changed index from ':' to 0
                        pmg_structure = AseAtomsAdaptor.get_structure(structure)
                        list_of_structures2.append(pmg_structure)
                        list_of_energies2.append(structure.get_potential_energy() / structure.get_global_number_of_atoms())
                        list_of_forces2.append(structure.get_forces())
                        list_of_stresses2.append(-1602.1766208 * structure.get_stress(voigt=False))
                    except Exception as e:
                        print(f"Error processing {file_path}: {e}")
print(len(list_of_structures2))
print(len(list_of_energies2))
print(len(list_of_forces2))
print(len(list_of_stresses2))

list_of_structures = list_of_structures1+list_of_structures2
list_of_energies = list_of_energies1+list_of_energies2
list_of_forces = list_of_forces1+list_of_forces2
list_of_stresses = list_of_stresses1+list_of_stresses2
print(len(list_of_structures))
print(len(list_of_energies))
print(len(list_of_forces))
print(len(list_of_stresses))

chgnet = CHGNet.load()
epochs = 500
lr = 1e-3

dataset = StructureData(
    structures=list_of_structures,
    energies=list_of_energies,
    forces=list_of_forces,
    stresses=list_of_stresses
)

train_loader, val_loader, test_loader = get_train_val_test_loader(
    dataset, batch_size=5, train_ratio=0.8, val_ratio=0.1
)

trainer = Trainer(
    model=chgnet,
    targets="efs",
    optimizer="RAdam",
    criterion="MSE",
    learning_rate=lr,
    epochs=epochs,
    use_device="cuda:0",
)

trainer.train(train_loader, val_loader, test_loader,save_dir="./efs",save_test_result=False)