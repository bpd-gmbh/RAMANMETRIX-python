import sys
import os

# search among default locations of RAMANMETRIX installation
sys.path.append(os.path.normpath(os.path.join(
    os.getenv("LOCALAPPDATA"), r"Programs\RAMANMETRIX\server")))

# Import desired RAMANMETRIX modules
from pyRamanmetrix import SpData, preprocess, train, predict
from pyRamanmetrix import export_obj2pkl, import_pkl2obj, export_results2zip

# Load training data and parse the metadata
data = SpData()
data.load("ascitic-fluid_bacteria_gram-negative(with_metadata).zip")
data.extract_metadata()['Metadata tables']

# Set parameters
data.parameters['despike_type'] = 'default'
data.parameters['model_validation'] = 'batch'
data.parameters['model_type'] = 'pcalda'
data.parameters['model_ncomp_auto'] = True

# Preprocess training data
data = preprocess.despike(data)
data = preprocess.calibrate(data, update_reference=True)
data = data.get_corr("corr_calib")
data = data.aggregate_by(data.parameters["calib_aggr_by"])
data_calib = data.copy()  # optional, may be used for results export
data = preprocess.background(data, update_reference=True)
data = data.aggregate_by(data.parameters["baseline_aggr_by"])
data = preprocess.normalize(data, update_reference=True)
data = data.get_corr("corr_prpr")

# Quality check and training
data = preprocess.quality(data)
data = train(data)

# Export parameters and model
with open("exported_model.pkl", "wb") as file:
    exported_model, exported_md5 = export_obj2pkl({"parameters": data.parameters, "models": data.models})
    print(f"MD5 of exported model: {exported_md5}")
    file.write(exported_model.read())

# Export results
with open("results.zip", "wb") as zf:
    results_zip = export_results2zip(data.parameters, data=data, data_calib=data_calib, models=data.models)
    zf.write(results_zip.read())
