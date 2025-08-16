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

compositions = ['AuCuSi','CaMgAg','CeAlCo','LaAlCo','MgCuY','ZrAlCu']
ratios=['226','244','262','424','442','622']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test/2_cal_{ratio}/"
        for scale in scales: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{ratio}{scale}/{step}/OUTCAR")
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
compositions = ['CoTaB','FeNbB','IrNiTa','MoCoB','PdNiP','PtNiP']
ratios=['226','244','262','424','442','622']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for scale in scales: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{ratio}{scale}/{step}/OUTCAR")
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
compositions = ['TiZrBe']
ratios=['226','244','262','424','442','622']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for scale in scales: 
            for step in range(6, 16):
                file_path = os.path.join(file_dir, f"{ratio}{scale}/{step}/OUTCAR")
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
compositions = ['NiNb','NiTa']
ratios=['28','46','64','82']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for scale in scales: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{ratio}{scale}/{step}/OUTCAR")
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
compositions = ['CaAl','CuHf','CuZr','PdSi']
ratios=['28','46','64','82']
scales = ['+0.02','+0.05','_0.02','_0.05']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test/2_cal_{ratio}/"
        for scale in scales: 
            for step in range(1, 11):
                file_path = os.path.join(file_dir, f"{ratio}{scale}/{step}/OUTCAR")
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

compositions = ['AuCuSi','CaMgAg','CeAlCo','LaAlCo','MgCuY','ZrAlCu']
ratios=['226','244','262','424','442','622']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test/2_cal_{ratio}/"
        for step in range(1, 11):
            file_path = os.path.join(file_dir, f"{ratio}/{step}/OUTCAR")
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
compositions = ['CoTaB','FeNbB','IrNiTa','MoCoB','PdNiP','PtNiP']
ratios=['226','244','262','424','442','622']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for step in range(1, 11):
            file_path = os.path.join(file_dir, f"{ratio}/{step}/OUTCAR")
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
compositions = ['TiZrBe']
ratios=['226','244','262','424','442','622']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for step in range(6, 16):
            file_path = os.path.join(file_dir, f"{ratio}/{step}/OUTCAR")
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
compositions = ['NiNb','NiTa']
ratios=['28','46','64','82']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test_aimd/"
        for step in range(1, 11):
            file_path = os.path.join(file_dir, f"{ratio}/{step}/OUTCAR")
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
compositions = ['CaAl','CuHf','CuZr','PdSi']
ratios=['28','46','64','82']
for com in compositions:
    for ratio in ratios: 
        file_dir = f"/home/gxh/chg/data/{com}/test/2_cal_{ratio}/"
        for step in range(1, 11):
            file_path = os.path.join(file_dir, f"{ratio}/{step}/OUTCAR")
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

chgnet = CHGNet.from_file('/home/gxh/chg/pretrain4/efs/bestF_epoch492_e5_f129_s167_mNA.pth.tar')

eners = []
forcs = []
stres = []
for i in range(0,len(list_of_structures)):
    prediction = chgnet.predict_structure(list_of_structures[i])
    eners.append(prediction['e'])
    forcs.append(prediction['f'])
    stres.append(prediction['s'])

df = pd.DataFrame()
df['e_true'] = list_of_energies
df['e_pred'] = eners
df['f_true'] = list_of_forces
df['f_pred'] = forcs
df['s_true'] = list_of_stresses
df['s_pred'] = stres

df['f_pred_flat'] = df['f_pred'].apply(lambda x: x.ravel())
forcs_flat_p = df['f_pred_flat'].explode().reset_index(drop=True)
print(forcs_flat_p.shape)
df['f_true_flat'] = df['f_true'].apply(lambda x: x.ravel())
forcs_flat_t = df['f_true_flat'].explode().reset_index(drop=True)
print(forcs_flat_t.shape)

df['s_pred_flat'] = df['s_pred'].apply(lambda x: x.ravel())
stres_flat_p = df['s_pred_flat'].explode().reset_index(drop=True)
print(stres_flat_p.shape)
df['s_true_flat'] = df['s_true'].apply(lambda x: x.ravel())
stres_flat_t= df['s_true_flat'].explode().reset_index(drop=True)
print(stres_flat_t.shape)
# 保存能量到txt文件
with open('energies.txt', 'w') as f:
    for e_true, e_pred in zip(df['e_true'], df['e_pred']):
        f.write(f"{e_true} {e_pred}\n")

# 保存力到txt文件
with open('forces.txt', 'w') as f:
    for f_true, f_pred in zip(forcs_flat_t, forcs_flat_p):
        f.write(f"{f_true} {f_pred}\n")

# 保存应力到txt文件
with open('stresses.txt', 'w') as f:
    for s_true, s_pred in zip(stres_flat_t, stres_flat_p):
        f.write(f"{s_true} {s_pred}\n")

# 计算MAE
mae = np.mean(np.abs(df['e_true'] - df['e_pred']))
mae2 = np.mean(np.abs(forcs_flat_t - forcs_flat_p))
mae3 = np.mean(np.abs(stres_flat_t*-0.1 - stres_flat_p))
# 计算RMSE
rmse = np.sqrt(np.mean((df['e_true'] - df['e_pred']) ** 2))
rmse2 = np.sqrt(np.mean((forcs_flat_t - forcs_flat_p) ** 2))
rmse3 = np.sqrt(np.mean((stres_flat_t*-0.1 - stres_flat_p) ** 2))
# 计算R²
sst2 = np.sum((forcs_flat_t - np.mean(forcs_flat_t)) ** 2)
ssr2 = np.sum((forcs_flat_p - np.mean(forcs_flat_t)) ** 2)
r22 = ssr2 / sst2
sst = np.sum((df['e_true'] - np.mean(df['e_true'])) ** 2)
ssr = np.sum((df['e_pred'] - np.mean(df['e_true'])) ** 2)
r2 = ssr / sst
sst3 = np.sum((stres_flat_t*-0.1 - np.mean(stres_flat_t*-0.1)) ** 2)
ssr3 = np.sum((stres_flat_p - np.mean(stres_flat_t*-0.1)) ** 2)
r23 = ssr3 / sst3

print(f"e_MAE: {mae*1000}")
print(f"f_MAE: {mae2*1000}")
print(f"s_MAE: {mae3}")
print(f"e_RMSE: {rmse*1000}")
print(f"f_RMSE: {rmse2*1000}")
print(f"s_RMSE: {rmse3*1000}")
print(f"e_R²: {r2}")
print(f"f_R²: {r22}")
print(f"s_R²: {r23}")