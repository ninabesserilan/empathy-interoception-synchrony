import pandas as pd
from pathlib import Path
import pickle

from data_loader import data_loader


from prepare_sample_to_rsa import prepare_sample_for_analysis
from rsa_calculation import calculate_rsa

from excluded_subs_data import excluded_subs_data

import matplotlib.pyplot as plt
import numpy as np



dic_for_rsa_18m = Path('/Users/nina/Desktop/University of Vienna/PhD projects/infant interoception/code/python code/empathy-interoception-synchrony/Interpolate IBI data/after interpolation_18m.pkl')



parent_dir = Path(__file__).resolve().parent.parent


data_dict_18 = data_loader(dic_for_rsa_18m)

require_partner= False

        
valid_sample, excluded_subs = prepare_sample_for_analysis(data_dict_18, '18', min_session_length_sec= 60 , min_sdrr = 200, is_interpolation = True, missing_ibis_prop=0.20)

rsa_dict, excluded_unmatched_subs = calculate_rsa(valid_sample, '18', ibi_value_th = 70000, require_partner= False)

# # ---- RSA pickle ----

if require_partner== True:
        rsa_pickle_name = 'rsa_pickle_18m.pkl'
        excluded_sub_name = "excluded_subs_18m.xlsx"
else:
        rsa_pickle_name = 'rsa_pickle_18m_umatched_subs.pkl'
        excluded_sub_name = "excluded_subs_18m without unmatched partners.xlsx"



pickle_path = parent_dir / rsa_pickle_name
with open(pickle_path, "wb") as f:
    pickle.dump(rsa_dict, f)
print(f"All data saved to {pickle_path}")

# ---- Excluded subs Excel (one per condition) ----
excluded_dfs = excluded_subs_data(excluded_subs, excluded_unmatched_subs, data_dict_18)

for condition in ['chair', 'hammer']:
    output_path = parent_dir / f'{excluded_sub_name}_{condition}.xlsx'
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for task in ['distress', 'freeplay', 'reunion']:
            for participant in ['infant', 'mom']:
                sheet_name = f"{task}_{participant}"
                excluded_dfs[participant][condition][task].to_excel(writer, sheet_name=sheet_name, index=True)
    print(f"Saved {output_path}")

common_keys_chair = rsa_dict['chair']['freeplay'].keys() & rsa_dict['chair']['distress'].keys() & rsa_dict['chair']['distress'].keys()
common_keys_hammer = rsa_dict['hammer']['freeplay'].keys() & rsa_dict['hammer']['distress'].keys() & rsa_dict['hammer']['distress'].keys()
common_keys = common_keys_chair & common_keys_hammer

print(f"Number of mutual keys - chair: {len(common_keys_chair)}")
print(f"Number of mutual keys - hammer: {len(common_keys_hammer)}")
print(f"Number of mutual keys - together: {len(common_keys)}")
print("Mutual keys:", sorted(common_keys))



len(rsa_dict['chair']['freeplay'].keys())
len(rsa_dict['chair']['distress'].keys())
len(rsa_dict['chair']['distress'].keys())

len(rsa_dict['hammer']['freeplay'].keys())
len(rsa_dict['hammer']['distress'].keys())
len(rsa_dict['hammer']['distress'].keys())

from main_9m import common_keys_9m

common_longitudinal = common_keys & common_keys_9m