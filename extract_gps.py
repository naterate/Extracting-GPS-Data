import os
from PIL import Image
import piexif
from openpyxl import Workbook

# uses current directory
image_folder = os.getcwd()
print("Scanning images in:", image_folder)

# converts from Degrees/Minutes/Seconds to Decimal Degrees
def get_decimal_from_dms(dms, ref):
    degrees = dms[0][0] / dms[0][1]
    minutes = dms[1][0] / dms[1][1]
    seconds = dms[2][0] / dms[2][1]
    decimal = degrees + minutes / 60 + seconds / 3600
    if ref in ['S', 'W']:
        return -decimal
    else:
        return decimal

# take GPS data from photos
def extract_gps_info(img_path):
    img = Image.open(img_path)
    if "exif" not in img.info:
        return None

    exif_dict = piexif.load(img.info["exif"])
    gps_info = exif_dict.get("GPS", {})
    if not gps_info:
        return None

    lat = gps_info.get(piexif.GPSIFD.GPSLatitude)
    lat_ref = gps_info.get(piexif.GPSIFD.GPSLatitudeRef)
    lon = gps_info.get(piexif.GPSIFD.GPSLongitude)
    lon_ref = gps_info.get(piexif.GPSIFD.GPSLongitudeRef)
    if not all([lat, lat_ref, lon, lon_ref]):
        return None

    lat_ref = lat_ref.decode()
    lon_ref = lon_ref.decode()
    latitude = get_decimal_from_dms(lat, lat_ref)
    longitude = get_decimal_from_dms(lon, lon_ref)
    return latitude, longitude

# create excel spreadsheet
wb = Workbook()
ws = wb.active
ws.title = "GPS Data"
ws.append(["Filename", "Folder", "Latitude", "Longitude"])

# record data from photos in all subdirectories
count = 0
for root, _, files in os.walk(image_folder):
    for filename in files:
        if filename.lower().endswith((".jpg", ".jpeg")):
            full_path = os.path.join(root, filename)
            gps = extract_gps_info(full_path)
            if gps:
                relative_folder = os.path.relpath(root, image_folder)
                ws.append([filename, relative_folder, gps[0], gps[1]])
                count += 1

# save data to spreadsheet
if count > 0:
    excel_path = os.path.join(image_folder, "gps_data.xlsx")
    wb.save(excel_path)
    print("Exported GPS data for", count, "image(s) to:", excel_path)
else:
    print("No GPS data found in any images.")