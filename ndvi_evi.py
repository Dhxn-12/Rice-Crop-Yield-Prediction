import rasterio
import numpy as np

def calculate_ndvi_evi(tif_path):
    with rasterio.open(tif_path) as src:
        blue = src.read(2).astype(float)   # Sentinel-2 B2
        red  = src.read(4).astype(float)   # Sentinel-2 B4
        nir  = src.read(8).astype(float)   # Sentinel-2 B8

    # Avoid division by zero
    np.seterr(divide='ignore', invalid='ignore')

    ndvi = (nir - red) / (nir + red)
    evi  = 2.5 * (nir - red) / (nir + 6*red - 7.5*blue + 1)

    # Mean values
    ndvi_mean = float(np.nanmean(ndvi))
    evi_mean  = float(np.nanmean(evi))

    return ndvi_mean, evi_mean
