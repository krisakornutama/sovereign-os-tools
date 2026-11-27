from PIL import Image
from PIL.ExifTags import TAGS
import piexif

# Create a test image
img = Image.new('RGB', (800, 600), color='#66e3e6')
from PIL import ImageDraw
draw = ImageDraw.Draw(img)
draw.text((50, 50), 'TEST PHOTO WITH GPS', fill='#05131a')

# Create EXIF with GPS data (Bangkok coordinates)
exif_dict = {
    '0th': {
        piexif.ImageIFD.Make: 'TestPhone',
        piexif.ImageIFD.Model: 'Sovereign Test',
        piexif.ImageIFD.Software: 'Test Script',
        piexif.ImageIFD.DateTime: '2026:11:26 20:30:00',
    },
    'Exif': {
        piexif.ExifIFD.DateTimeOriginal: '2026:11:26 20:30:00',
        piexif.ExifIFD.DateTimeDigitized: '2026:11:26 20:30:00',
    },
    'GPS': {
        piexif.GPSIFD.GPSLatitudeRef: 'N',
        piexif.GPSIFD.GPSLatitude: ((13, 1), (44, 1), (3000, 100)),
        piexif.GPSIFD.GPSLongitudeRef: 'E',
        piexif.GPSIFD.GPSLongitude: ((100, 1), (31, 1), (0, 1)),
        piexif.GPSIFD.GPSAltitudeRef: 0,
        piexif.GPSIFD.GPSAltitude: (150, 1),
    }
}
exif_bytes = piexif.dump(exif_dict)
img.save('test-with-gps.jpg', 'jpeg', exif=exif_bytes, quality=90)
import os
print('Saved test-with-gps.jpg')
print('Size:', os.path.getsize('test-with-gps.jpg'))