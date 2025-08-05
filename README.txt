extract_gps.py
	Extracts GPS data from all photos in the folder the script is located in (and all subdirectories) and exports to an Excel spreadsheet.
	Records filename, folder, latitude, longitude.
	Decimals are not rounded.
	Data will be saved to gps_data.xlsx in the current working directory.
	The latitude and longitude can be directly inputted into maps to find the exact location.

	Note: If you want to run this program again, make sure the old gps_data.xlsx is closed, moved, or renamed.
	Note: Only works with .jpg or .jpeg images.
	Note: This script will take much longer if there are lots of nested subdirectories or empty folders. (2-3 minutes for ~5000 images)

test_gps_data.xlsx
	Included to show the output of the program but it uses made up data, so as to not leak any private data belonging to Brookfield Properties.

Instructions:
1. Install Python (https://www.python.org/downloads/)
	Make sure to click "Add python.exe to PATH" when installing
2. Open a PowerShell terminal and run "pip install Pillow piexif openpyxl"
3. Open a terminal in the folder with extract_gps.py and the photos you want to examine
4. Run "python extract_gps.py"
5. Make sure no error message appeared and that the number of images is as expected.
6. Open the gps_data.xlsx file (located in the same directory).