import pygame
import time
from datetime import datetime, timedelta

# Define working hours
# start_time = dtime(9, 0, 0)   # 9:00 AM
# end_time   = dtime(17, 0, 0)  # 5:00 PM
pygame.mixer.init()
WATER_AUDIO = "water.mp3"
EYE_AUDIO = "eyes.mp3"
EXERCISE_AUDIO = "exercise.mp3"
LOG_FILE = "health_log.txt"
WORK_START = datetime.combine(datetime.today(), datetime.strptime("09:00", "%H:%M").time())
WORK_END = datetime.combine(datetime.today(), datetime.strptime("17:00", "%H:%M").time())
total_water = 3.5  # liters
work_hours = (WORK_END - WORK_START).seconds / 3600  # 8 hours
water_interval = (WORK_END - WORK_START) / (total_water / 0.25)
eye_interval=timedelta(minutes=30)
physical_interval=timedelta(minutes=45)
next_water = WORK_START
next_eye = WORK_START + eye_interval
next_physical = WORK_START + physical_interval
def play_audio(file):
    """Play the audio file on loop."""
    pygame.mixer.music.load(file)
    pygame.mixer.music.play(-1)
def stop_audio():
    """Stop audio playback."""
    pygame.mixer.music.stop()
def log_event(event):
    """Log event with timestamp in file."""
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {event}\n")

print("Health Reminder Program Started (9 AM - 5 PM)")
while True:
    now = datetime.now()
    current_time = now.time()
    if now < WORK_START:
        # Sleep until 9 AM
        time.sleep((WORK_START - now).seconds)
        continue
    if now> WORK_END:
        print(f'WORK ENDED.PROGRAM EXITING..........')
        break
    if now>=next_water and now<=WORK_END:
            print("TIME TO DRINK 250 ml WATER")
            play_audio(WATER_AUDIO)
            while True:
                user_input=input("enter drank after drinking water ").strip().lower()
                if user_input=="drank":
                    stop_audio()
                log_event("drank2 250 ml water ")
                next_water+=water_interval
    if now>=next_eye and now<=WORK_END:
        print("TIME TO DO EYES EXERCISE")
        play_audio(EYE_AUDIO)
        while True:
            user_input=input("enter eydone after doing exercise").strip().lower()
            if user_input=="eydone":
                stop_audio()
            log_event("eydone")
            next_eye+=eye_interval
    if now>=next_physical and now<=WORK_END:
        print("TIME TO DO SOME PHYSICAL ACTIVITY")
        play_audio(EXERCISE_AUDIO)
        while True:
            user_input=input("Enter exdone after doing physical activity").strip().lower()
            if user_input=="exdone":
                stop_audio()
            log_event("exdone")
            next_physical+=physical_interval
    time.sleep(10) #check whether the countdown is not missed after every 10 seconds




















