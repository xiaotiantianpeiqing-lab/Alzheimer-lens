**ALZHEIMER LENS** 
----
<img width="349" height="377" alt="Screenshot 2026-12-07 133751" src="https://github.com/user-attachments/assets/28ec0f74-9f0c-4c13-98b1-07bf9e484470" />

An AI-asisted smart glasses for alzheimer's patients. To help Alzheimer's patients recognize people around, remember daily activities, and stay connected when needed.

**Background**
----
Imagine waking up one day and looking at the person sitting across from you at breakfast, someone you have known for decades, and not being able to remember who they are. And imagine needing to take your daily medication, but feeling afraid because you might forget if you've already taken it or miss the right time completely. 
This is the daily reality for millions of people living with Alzheimer’s disease. Memory loss takes away a person's independence, confidence, and peace of mind.
That is why I built Alzheimer Lens, an AI-assisted smart glasses designed to help patients recognize people around them, remember important daily activities, and stay connected to their families whenever they need help. 

**How to use**
----
1. power on your raspberry pi by plug it to the powerbank, wait for a moment (45 secs)
2. to recognize a face, just point the camera and hold it for aprox 10-20 secs, and the system will tell you their name and status by visual display and speaker.
3. for task reminder, when the time arrives, the system will remind you with visual display and speaker
4. for sos, when you are in need or danger, just press the push button on the right side and it will notice your relatives which have been recorded in database.
5. when the user is out from safe zone (radius ), there will be a notice to notify their relatives.
6. to add someone or tasks, go to the website and upload all the information needed there. 

**How it works**
----
1. For facial recognition, it capture faces using camera in real time then the AI model detects, then compared it with registered faces in the database to identify familiar people. The system will show in the screen and tell them by speakers their name and status, for example Clara, daughter. 
2. For activity reminders, when the scheduled time arrives, visual reminders show up in the micro OLED and audio reminders by the mini speaker
3. For GPS and SOS, the system detects when the user is out from the area and send messages to their family. Also the user can also push the button to send SOS reminder to their family when they are lost or need help.
4. the user can upload people faces and tasks to the database by website.

**Schematic**
----
<img width="1024" height="726" alt="1796644601413-36ed9d91-7721-46f3-a6fb-ab7830c075a2_1" src="https://github.com/user-attachments/assets/ef765866-5419-46c5-a525-204e53530133" />

files on schematic

**3D Models**
----
<img width="652" height="448" alt="image" src="https://github.com/user-attachments/assets/57b311ed-1c75-41dc-966c-d83516047868" />
<img width="532" height="368" alt="image" src="https://github.com/user-attachments/assets/00efc254-7dbc-4eb2-b8f4-b7fec45869d4" />
<img width="349" height="377" alt="image" src="https://github.com/user-attachments/assets/fc79bf97-2ec7-4b55-9850-325ef554ac63" />

files on CAD

**IRL Build**

<img width="4284" height="5712" alt="IMG_3694" src="https://github.com/user-attachments/assets/d257516b-af7f-4ccd-90a1-cee314f19eb7" />

(i have bought the parts and assembled it, but it is still going through debugging, so i only submit design submission)

**Pinout diagram**
----
<img width="2360" height="1640" alt="image" src="https://github.com/user-attachments/assets/bf20db0a-2679-4a37-9770-e20b34b1ceea" />

**Libraries used**
----
1. adafruit-blinka
2. adafruit-circuitpython-ssd1306
3. pyserial
4. picamera2
5. pygame

**OnShape Overall Assembly**
----
https://cad.onshape.com/documents/2eea6323ba4ee97a29db2759/w/b62227c49f91aa891918e975/e/366098fb6668be6272b26eab?renderMode=0&uiState=6b16b3c357731593a4096830

**LLM Usage Disclosure**
----
I used Gemini and ChatGPT to learn more about alzheimer, debug codes, and learn new things. 3D reference models used in CAD were sourced from other creators in GrabCad community.
