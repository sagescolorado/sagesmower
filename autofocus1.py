from picamera2 import Picamera2

def print_af_state(request):
    md = request.get_metadata()
    print(("Idle", "Scanning", "Success", "Fail")[md['AfState']], md.get('LensPosition'))

picam2 = Picamera2()
picam2.pre_callback = print_af_state
picam2.start(show_preview=True)
success = picam2.autofocus_cycle()
picam2.pre_callback = None