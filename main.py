"""Gesture Control Studio - PySide6 dashboard integrated with the existing gesture modules."""
import sys, time
from collections import deque
import cv2
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QMainWindow, QPushButton,
    QVBoxLayout, QHBoxLayout, QWidget, QListWidget, QListWidgetItem, QGridLayout)
from config import CAMERA_INDEX, CAMERA_WIDTH, CAMERA_HEIGHT, MAX_HANDS, DETECTION_CONFIDENCE, TRACKING_CONFIDENCE
from hand_detector import HandDetector
from finger_counter import FingerCounter
from count_stabilizer import CountStabilizer
from hand_tracker import HandTracker
from landmark_quality import LandmarkQualityChecker
from gesture_recognition import GestureRecognizer
from gesture_stabilizer import GestureStabilizer
from gesture_action_controller import GestureActionController
from gesture_actions import GestureActions
from action_history import ActionHistory
from computer_control import ComputerControl
from media_control import MediaControl
from presentation_control import PresentationControl
from mouse_control import MouseControl
from keyboard_control import KeyboardControl

class VisionWorker(QThread):
    frame_ready = Signal(QImage)
    metrics_ready = Signal(dict)
    activity = Signal(str)
    error = Signal(str)

    def __init__(self, camera_index=CAMERA_INDEX, parent=None):
        super().__init__(parent)
        self.camera_index = camera_index
        self._stop = False
        self._pause = False
        self._clear_history = False
        self._reset = False
        self.mode = "Normal"
        self.actions = deque(maxlen=80)
        self.last_volume_time = 0.0
        self.action_history = ActionHistory(max_history=10)
        self.computer = ComputerControl(volume_step=0.10)
        self.media = MediaControl()
        self.presentation = PresentationControl()
        self.mouse = MouseControl(smoothing=0.35)
        self.keyboard = KeyboardControl()

    def stop(self): self._stop = True
    def toggle_pause(self): self._pause = not self._pause
    def clear_history(self): self._clear_history = True
    def reset_states(self): self._reset = True

    def _record(self, gesture, action, track_id=0):
        message = f"{gesture}  →  {action}"
        self.actions.appendleft(message)
        self.action_history.add_action(track_id=track_id, gesture=gesture, action=action)
        self.activity.emit(message)

    def _execute(self, gesture, track_id, landmarks):
        mode = self.mode
        action = None
        # Continuous cursor motion in mouse mode.
        if mode == "Mouse" and landmarks and len(landmarks) > 8:
            tip = landmarks[8]
            if gesture == "Pointing" or self.mouse.dragging:
                self.mouse.move_to(1.0-float(tip['x']), float(tip['y']))
        if mode == "Computer" and gesture in ("Peace", "Rock") and time.perf_counter()-self.last_volume_time >= 0.45:
            self.last_volume_time = time.perf_counter()
            if gesture == "Peace": self.computer.volume_up(); action = "Volume up"
            else: self.computer.volume_down(); action = "Volume down"
        if mode == "Computer":
            mapping = {"Pointing": (self.media.play_pause,"Play/Pause"), "I Love You": (self.media.next_track,"Next track"), "Three": (self.media.previous_track,"Previous track"), "Fist": (self.computer.toggle_mute,"Toggle mute")}
            if gesture in mapping:
                fn, action = mapping[gesture]; fn()
            elif gesture == "Open Palm": self.mode="Normal"; action="Exit Computer mode"
        elif mode == "Presentation":
            mapping = {"Peace":(self.presentation.next_slide,"Next slide"),"Rock":(self.presentation.previous_slide,"Previous slide"),"Pointing":(self.presentation.start_presentation,"Start slideshow"),"Fist":(self.presentation.black_screen,"Toggle black screen")}
            if gesture in mapping: fn,action=mapping[gesture]; fn()
            elif gesture=="Open Palm": self.presentation.exit_presentation(); self.mode="Normal"; action="Exit Presentation mode"
        elif mode == "Mouse":
            mapping={"Peace":(self.mouse.left_click,"Left click"),"Rock":(self.mouse.right_click,"Right click"),"Three":(self.mouse.double_click,"Double click"),"Fist":(self.mouse.toggle_drag,"Toggle drag")}
            if gesture in mapping: fn,action=mapping[gesture]; fn()
            elif gesture=="Open Palm": self.mouse.stop_drag(); self.mode="Normal"; action="Exit Mouse mode"
        elif mode == "Keyboard":
            mapping={"Peace":(self.keyboard.press_enter,"Enter"),"Rock":(self.keyboard.press_escape,"Escape"),"Pointing":(self.keyboard.press_backspace,"Backspace"),"Fist":(self.keyboard.press_space,"Space"),"I Love You":(self.keyboard.press_tab,"Tab")}
            if gesture in mapping: fn,action=mapping[gesture]; fn()
            elif gesture=="Open Palm": self.keyboard.cleanup(); self.mode="Normal"; action="Exit Keyboard mode"
        else:
            entries={"Four":"Mouse","Three":"Keyboard","Call Me":"Presentation","I Love You":"Computer"}
            if gesture in entries: self.mode=entries[gesture]; action=f"Enter {self.mode} mode"
            else:
                result=GestureActions(cooldown=0.0).execute_action(gesture)
                if result: action=result['action']
        if action: self._record(gesture, action, track_id)

    def run(self):
        camera=cv2.VideoCapture(self.camera_index)
        camera.set(cv2.CAP_PROP_FRAME_WIDTH,CAMERA_WIDTH); camera.set(cv2.CAP_PROP_FRAME_HEIGHT,CAMERA_HEIGHT)
        if not camera.isOpened(): self.error.emit("Could not open camera. Check camera permission or index."); return
        detector=HandDetector(max_hands=MAX_HANDS,detection_confidence=DETECTION_CONFIDENCE,tracking_confidence=TRACKING_CONFIDENCE)
        counter=FingerCounter(); tracker=HandTracker(max_distance=180,max_missing_frames=8); quality=LandmarkQualityChecker()
        recognizer=GestureRecognizer(); controller=GestureActionController(confirmation_time=0.75)
        count_stabilizers={}; gesture_stabilizers={}; prev=time.perf_counter(); fps=0.0
        total_count=0; stable_total=0; current_gesture="—"; hand_count=0; valid_count=0
        try:
            while not self._stop:
                if self._reset:
                    tracker.tracks.clear(); count_stabilizers.clear(); gesture_stabilizers.clear(); controller.reset(); self.mode="Normal"; self._reset=False
                    self.activity.emit("System state reset")
                if self._clear_history: self.actions.clear(); self._clear_history=False; self.activity.emit("Activity history cleared")
                ok,frame=camera.read()
                if not ok: self.error.emit("Camera frame read failed"); break
                frame=cv2.flip(frame,1); hand_count=0; valid_count=0; total_count=0; stable_total=0; current_gesture="—"
                if not self._pause:
                    frame,hands=detector.find_hands(frame,draw=True); hands=tracker.update(hands); hand_count=len(hands)
                    active=set(tracker.tracks.keys())
                    count_stabilizers={k:v for k,v in count_stabilizers.items() if k in active}; gesture_stabilizers={k:v for k,v in gesture_stabilizers.items() if k in active}
                    for hand in hands:
                        tid=hand.get('track_id',hand.get('id',0)); lm=hand['landmarks']; q=quality.evaluate_hand(hand); is_valid=q.get('valid',False)
                        box=hand.get('bounding_box',{}); color=(80,230,120) if is_valid else (40,60,240)
                        if box: cv2.rectangle(frame,(box.get('x_min',0),box.get('y_min',0)),(box.get('x_max',0),box.get('y_max',0)),color,2)
                        if not is_valid: controller.update(track_id=tid,stable_gesture="Unknown"); continue
                        valid_count+=1; count,results=counter.count_fingers(lm); total_count+=count
                        if tid not in count_stabilizers: count_stabilizers[tid]=CountStabilizer(window_size=7,minimum_votes=4)
                        stable_count=count_stabilizers[tid].update(count); stable_total+=stable_count
                        raw=recognizer.recognize_gesture(results)['gesture']
                        if tid not in gesture_stabilizers: gesture_stabilizers[tid]=GestureStabilizer(window_size=7,minimum_votes=4)
                        stable=gesture_stabilizers[tid].update(raw); current_gesture=stable
                        triggered=controller.update(track_id=tid,stable_gesture=stable)
                        if triggered: self._execute(triggered,tid,lm)
                        label=f"{hand.get('label','Hand')} #{tid} | {count} fingers | {stable}"
                        cv2.putText(frame,label,(max(8,box.get('x_min',10)),max(22,box.get('y_min',20)-8)),cv2.FONT_HERSHEY_SIMPLEX,.48,(235,245,255),1,cv2.LINE_AA)
                elapsed=time.perf_counter()-prev; prev=time.perf_counter(); fps=0.9*fps+0.1*(1/max(elapsed,1e-6)) if fps else 1/max(elapsed,1e-6)
                cv2.putText(frame,f"MODE: {self.mode.upper()}  |  {'PAUSED' if self._pause else 'RUNNING'}",(12,28),cv2.FONT_HERSHEY_SIMPLEX,.55,(80,220,255),2)
                cv2.putText(frame,f"Hands: {hand_count}  Valid: {valid_count}  Fingers: {stable_total}",(12,54),cv2.FONT_HERSHEY_SIMPLEX,.48,(255,255,255),1)
                rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB); h,w,ch=rgb.shape; qimg=QImage(rgb.data,w,h,ch*w,QImage.Format_RGB888).copy(); self.frame_ready.emit(qimg)
                self.metrics_ready.emit({'fps':fps,'hands':hand_count,'valid':valid_count,'fingers':stable_total,'gesture':current_gesture,'mode':self.mode,'paused':self._pause,'processing_ms':elapsed*1000})
        finally:
            camera.release(); detector.close(); self.mouse.cleanup(); self.keyboard.cleanup()

class InfoCard(QFrame):
    def __init__(self,title,value,subtitle=""):
        super().__init__(); self.setObjectName('InfoCard'); l=QVBoxLayout(self); l.setContentsMargins(16,14,16,14); l.setSpacing(6)
        t=QLabel(title.upper()); t.setObjectName('CardTitle'); self.value=QLabel(value); self.value.setObjectName('CardValue'); self.sub=QLabel(subtitle); self.sub.setObjectName('CardSubtitle'); self.sub.setWordWrap(True); l.addWidget(t); l.addWidget(self.value); l.addWidget(self.sub)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle('Gesture Control Studio'); self.resize(1400,880); self.setMinimumSize(1080,700); self.worker=None
        root=QWidget(); root.setObjectName('Root'); self.setCentralWidget(root); layout=QHBoxLayout(root); layout.setContentsMargins(0,0,0,0)
        side=QFrame(); side.setObjectName('Sidebar'); side.setFixedWidth(220); sl=QVBoxLayout(side); sl.setContentsMargins(20,24,16,20)
        brand=QLabel('✦  GESTURE\n     CONTROL'); brand.setObjectName('Brand'); sl.addWidget(brand); sl.addSpacing(24)
        for txt in ['WORKSPACE','◉  Dashboard','✋  Gesture Recognition','⌨  Control Modes','▤  Activity History']:
            lab=QLabel(txt); lab.setObjectName('NavCaption' if txt=='WORKSPACE' else 'NavButtonLabel'); sl.addWidget(lab)
        sl.addStretch(); self.side_status=QLabel('●  SYSTEM READY\nCamera disconnected'); self.side_status.setObjectName('SideStatus'); sl.addWidget(self.side_status); layout.addWidget(side)
        main=QWidget(); ml=QVBoxLayout(main); ml.setContentsMargins(26,22,26,22); ml.setSpacing(16); layout.addWidget(main,1)
        top=QHBoxLayout(); titlebox=QVBoxLayout(); title=QLabel('Dashboard'); title.setObjectName('PageTitle'); subtitle=QLabel('Control your computer with natural hand gestures.'); subtitle.setObjectName('PageSubtitle'); titlebox.addWidget(title); titlebox.addWidget(subtitle); top.addLayout(titlebox); top.addStretch(); self.badge=QLabel('●  READY'); self.badge.setObjectName('StatusBadge'); top.addWidget(self.badge); ml.addLayout(top)
        cards=QHBoxLayout(); self.finger=InfoCard('Finger Count','0','Stable total (0–10)'); self.gesture=InfoCard('Gesture','—','Stabilized recognition'); self.mode=InfoCard('Active Mode','Normal','Gesture control mode'); self.perf=InfoCard('Performance','— FPS','Frame processing');
        for c in [self.finger,self.gesture,self.mode,self.perf]: cards.addWidget(c)
        ml.addLayout(cards)
        content=QHBoxLayout(); cam=QFrame(); cam.setObjectName('Panel'); cl=QVBoxLayout(cam); camtop=QHBoxLayout(); ct=QLabel('Live Camera'); ct.setObjectName('SectionTitle'); self.cam_badge=QLabel('● OFFLINE'); self.cam_badge.setObjectName('OfflineBadge'); camtop.addWidget(ct); camtop.addStretch(); camtop.addWidget(self.cam_badge); cl.addLayout(camtop)
        self.preview=QLabel('Camera is stopped\nClick Start Camera to begin'); self.preview.setAlignment(Qt.AlignCenter); self.preview.setMinimumSize(500,340); self.preview.setObjectName('Preview'); cl.addWidget(self.preview,1)
        buttons=QHBoxLayout(); self.start=QPushButton('▶  Start Camera'); self.start.setObjectName('PrimaryButton'); self.stop=QPushButton('■  Stop'); self.stop.setObjectName('SecondaryButton'); self.stop.setEnabled(False); self.pause=QPushButton('Ⅱ  Pause'); self.pause.setObjectName('SecondaryButton'); self.reset=QPushButton('↻  Reset'); self.clear=QPushButton('Clear History'); buttons.addWidget(self.start); buttons.addWidget(self.stop); buttons.addWidget(self.pause); buttons.addWidget(self.reset); buttons.addWidget(self.clear); cl.addLayout(buttons); content.addWidget(cam,2)
        right=QVBoxLayout(); modes=QFrame(); modes.setObjectName('Panel'); msl=QVBoxLayout(modes); mh=QLabel('Control Modes'); mh.setObjectName('SectionTitle'); msl.addWidget(mh); self.mode_labels={}
        for key,icon,desc in [('Keyboard','⌨','Gesture key controls'),('Mouse','▣','Cursor, clicks and drag'),('Computer','♫','Volume and media'),('Presentation','▤','Slide navigation')]:
            row=QFrame(); row.setObjectName('ModeRow'); rl=QHBoxLayout(row); rl.setContentsMargins(10,8,10,8); il=QLabel(icon); il.setObjectName('ModeIcon'); v=QVBoxLayout(); nm=QLabel(key); nm.setObjectName('ModeName'); ds=QLabel(desc); ds.setObjectName('ModeDescription'); v.addWidget(nm); v.addWidget(ds); rl.addWidget(il); rl.addLayout(v,1); status=QLabel('READY'); status.setObjectName('ReadyLabel'); rl.addWidget(status); self.mode_labels[key]=status; msl.addWidget(row)
        right.addWidget(modes)
        hist=QFrame(); hist.setObjectName('Panel'); hl=QVBoxLayout(hist); hh=QLabel('Recent Activity'); hh.setObjectName('SectionTitle'); hl.addWidget(hh); self.history=QListWidget(); self.history.setObjectName('HistoryList'); hl.addWidget(self.history); right.addWidget(hist,1); content.addLayout(right,1); ml.addLayout(content,1)
        foot=QLabel('GESTURE CONTROL STUDIO  •  PySide6  •  OpenCV  •  MediaPipe'); foot.setObjectName('FooterText'); ml.addWidget(foot)
        self.start.clicked.connect(self.start_camera); self.stop.clicked.connect(self.stop_camera); self.pause.clicked.connect(self.toggle_pause); self.reset.clicked.connect(self.reset_states); self.clear.clicked.connect(self.clear_history)
        self.setStyleSheet(STYLE)
    def start_camera(self):
        if self.worker and self.worker.isRunning(): return
        self.worker=VisionWorker(); self.worker.frame_ready.connect(self.show_frame); self.worker.metrics_ready.connect(self.update_metrics); self.worker.activity.connect(self.add_activity); self.worker.error.connect(self.show_error); self.worker.start(); self.start.setEnabled(False); self.stop.setEnabled(True); self.badge.setText('● LIVE'); self.cam_badge.setText('● ONLINE'); self.side_status.setText('●  SYSTEM ACTIVE\nCamera connected')
    def stop_camera(self):
        if self.worker: self.worker.stop(); self.worker.wait(3000)
        self.start.setEnabled(True); self.stop.setEnabled(False); self.badge.setText('● STOPPED'); self.cam_badge.setText('● OFFLINE'); self.side_status.setText('●  SYSTEM READY\nCamera disconnected'); self.preview.setText('Camera is stopped\nClick Start Camera to begin')
    def show_frame(self,img): self.preview.setPixmap(QPixmap.fromImage(img).scaled(self.preview.size(),Qt.KeepAspectRatio,Qt.SmoothTransformation))
    def update_metrics(self,d):
        self.finger.value.setText(str(d['fingers'])); self.gesture.value.setText(d['gesture']); self.mode.value.setText(d['mode']); self.perf.value.setText(f"{d['fps']:.1f} FPS"); self.perf.sub.setText(f"{d['processing_ms']:.1f} ms/frame  •  {d['hands']} hands")
        for k,l in self.mode_labels.items(): l.setText('ACTIVE' if d['mode']==k else 'READY')
        self.pause.setText('▶ Resume' if d['paused'] else 'Ⅱ Pause')
    def toggle_pause(self):
        if self.worker: self.worker.toggle_pause()
    def reset_states(self):
        if self.worker: self.worker.reset_states()
    def clear_history(self):
        if self.worker: self.worker.clear_history(); self.history.clear()
    def add_activity(self,s): QListWidgetItem('•  '+s,self.history)
    def show_error(self,s): self.badge.setText('● ERROR'); self.add_activity(s)
    def closeEvent(self,e): self.stop_camera(); e.accept()

STYLE="""
QWidget#Root {background:#0B1020;color:#E7ECF5;font-family:'Segoe UI';}
QFrame#Sidebar {background:#0D1426;border-right:1px solid #1D2940;}
QLabel#Brand {color:#72D8FF;font-size:19px;font-weight:800;}
QLabel#NavCaption {color:#64748B;font-size:10px;font-weight:700;letter-spacing:2px;padding:4px;}
QLabel#NavButtonLabel {color:#9AA9C0;font-size:12px;padding:8px;}
QLabel#SideStatus {background:#111C31;color:#9AA9C0;border:1px solid #23334F;border-radius:10px;padding:12px;font-size:11px;}
QLabel#PageTitle {font-size:27px;font-weight:750;color:#F1F5FB;} QLabel#PageSubtitle {color:#8392AA;font-size:13px;}
QLabel#StatusBadge {background:#172B40;color:#65D9FF;border:1px solid #254D68;padding:8px 12px;border-radius:10px;font-size:10px;font-weight:700;}
QFrame#InfoCard,QFrame#Panel {background:#111A2C;border:1px solid #202D45;border-radius:14px;}
QLabel#CardTitle {color:#7D8EA9;font-size:10px;font-weight:700;letter-spacing:1px;} QLabel#CardValue {color:#EAF2FC;font-size:24px;font-weight:750;} QLabel#CardSubtitle {color:#71829D;font-size:11px;}
QLabel#SectionTitle {color:#E7EDF8;font-size:15px;font-weight:700;} QLabel#OfflineBadge {color:#F87171;background:#351D2A;padding:6px 9px;border-radius:8px;font-size:10px;font-weight:700;}
QLabel#Preview {background:#080D18;border:1px dashed #2B3B55;border-radius:12px;color:#A8B6CA;font-size:15px;}
QPushButton#PrimaryButton {background:#1C9BC9;color:#04111B;border:none;border-radius:8px;padding:11px 15px;font-weight:700;} QPushButton#PrimaryButton:hover {background:#5AD2FF;}
QPushButton#SecondaryButton {background:#18243A;color:#C9D5E7;border:1px solid #2A3B57;border-radius:8px;padding:10px 12px;} QPushButton#SecondaryButton:hover {background:#23344F;}
QFrame#ModeRow {background:#0D1628;border:1px solid #1D2A41;border-radius:9px;} QLabel#ModeIcon {color:#65D9FF;font-size:18px;} QLabel#ModeName {color:#E5EDF8;font-weight:700;} QLabel#ModeDescription {color:#71829D;font-size:10px;} QLabel#ReadyLabel {color:#6EE7B7;background:#102B25;padding:5px 8px;border-radius:7px;font-size:9px;font-weight:700;}
QListWidget#HistoryList {background:#0D1628;border:1px solid #1D2A41;border-radius:8px;color:#9FB0C7;} QLabel#FooterText {color:#52627B;font-size:10px;}
"""

def main():
    app=QApplication(sys.argv); w=MainWindow(); w.show(); sys.exit(app.exec())
if __name__=='__main__': main()
