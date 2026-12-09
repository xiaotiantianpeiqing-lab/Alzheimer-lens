from picamera2 import Picamera2
from PIL import Image

picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
picam2.configure(config)
picam2.start()

print("[TES] Mengambil frame...")
frame_array = picam2.capture_array()
pil_img = Image.fromarray(frame_array)

pil_img.save("foto_tes.jpg")
print("[SUCCESS] Foto berhasil disimpan sebagai 'foto_tes.jpg'")

picam2.stop()
