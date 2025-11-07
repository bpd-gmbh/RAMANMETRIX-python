import sys
import os

# search among default locations of RAMANMETRIX installation
sys.path.append(os.path.normpath(os.path.join(
    os.getenv("LOCALAPPDATA"), r"Programs\RAMANMETRIX\server")))

# Import desired RAMANMETRIX modules
from pyRamanmetrix import SpData, preprocess, train, predict
from pyRamanmetrix import export_obj2pkl, import_pkl2obj, export_results2zip

# Load test data, parameters, and model
data_test = SpData()
data_test.load("ascitic-fluid_bacteria_minimal_test.zip")
data_test.extract_metadata()['Metadata tables']

with open("exported_model.pkl", "rb") as file:
    imported_model, imported_md5 = import_pkl2obj(file.read())
    print(f"MD5 of imported model: {imported_md5}")
    data_test.parameters, data_test.models = imported_model["parameters"], imported_model["models"]

# Preprocess and predict test data
data_test = preprocess.despike(data_test)
data_test = preprocess.calibrate(data_test)
data_test = data_test.get_corr("corr_calib")
data_test = data_test.aggregate_by(data_test.parameters["calib_aggr_by"])
data_test = preprocess.background(data_test)
data_test = data_test.aggregate_by(data_test.parameters["baseline_aggr_by"])
data_test = preprocess.normalize(data_test)
data_test = data_test.get_corr("corr_prpr")
data_test = preprocess.quality(data_test)
data_test = predict(data_test)

# The resulting object contains prediction results as a 'dict' under "results" attribute.
# To see the available dict fields use the following line
print(data_test.results.keys())

# Export results as ZIP file
with open("exported_test_results.zip", "wb") as f:
    results_zip = export_results2zip(data_test.parameters, data=data_test, models=data_test.models)
    f.write(results_zip.read())
