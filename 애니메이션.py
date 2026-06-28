from cs1graphics import *
import time

CANVAS_W = 500
CANVAS_H = 600
SKY_BLUE = (135, 206, 235)

START_X = 250
START_Y = 380


def draw_obj():
    dora = Layer()

    body = Ellipse(100, 115)
    body.setFillColor((0, 170, 255))
    body.setBorderColor('black')
    body.setBorderWidth(2)
    body.moveTo(0, 15)
    dora.add(body)

    belly = Ellipse(78, 82)
    belly.setFillColor('white')
    belly.setBorderColor('black')
    belly.setBorderWidth(1.5)
    belly.moveTo(0, 35)
    dora.add(belly)

    pocket = Ellipse(58, 34)
    pocket.setFillColor('white')
    pocket.setBorderColor('black')
    pocket.setBorderWidth(1.5)
    pocket.moveTo(0, 58)
    dora.add(pocket)

    collar = Rectangle(88, 12)
    collar.setFillColor((255, 0, 0))
    collar.setBorderColor('black')
    collar.setBorderWidth(1.5)
    collar.moveTo(0, -38)
    dora.add(collar)

    bell = Circle(14)
    bell.setFillColor((255, 215, 0))
    bell.setBorderColor('black')
    bell.setBorderWidth(1.5)
    bell.moveTo(0, -25)
    dora.add(bell)

    bell_inner = Circle(4)
    bell_inner.setFillColor('black')
    bell_inner.moveTo(0, -21)
    dora.add(bell_inner)

    head = Circle(78)
    head.setFillColor((0, 170, 255))
    head.setBorderColor('black')
    head.setBorderWidth(2)
    head.moveTo(0, -110)
    dora.add(head)

    face = Ellipse(118, 108)
    face.setFillColor('white')
    face.setBorderColor('black')
    face.setBorderWidth(1.8)
    face.moveTo(0, -98)
    dora.add(face)

    eye_l = Ellipse(32, 42)
    eye_l.setFillColor('white')
    eye_l.setBorderColor('black')
    eye_l.setBorderWidth(1.5)
    eye_l.moveTo(-18, -155)
    dora.add(eye_l)

    eye_r = Ellipse(32, 42)
    eye_r.setFillColor('white')
    eye_r.setBorderColor('black')
    eye_r.setBorderWidth(1.5)
    eye_r.moveTo(18, -155)
    dora.add(eye_r)

    pupil_l = Ellipse(10, 16)
    pupil_l.setFillColor('black')
    pupil_l.moveTo(-10, -152)
    dora.add(pupil_l)

    pupil_r = Ellipse(10, 16)
    pupil_r.setFillColor('black')
    pupil_r.moveTo(10, -152)
    dora.add(pupil_r)

    shine_l = Circle(3)
    shine_l.setFillColor('white')
    shine_l.setBorderColor('white')
    shine_l.moveTo(-8, -156)
    dora.add(shine_l)

    shine_r = Circle(3)
    shine_r.setFillColor('white')
    shine_r.setBorderColor('white')
    shine_r.moveTo(12, -156)
    dora.add(shine_r)

    nose = Circle(13)
    nose.setFillColor((255, 0, 0))
    nose.setBorderColor('black')
    nose.setBorderWidth(1.5)
    nose.moveTo(0, -118)
    dora.add(nose)

    nose_shine = Circle(4)
    nose_shine.setFillColor('white')
    nose_shine.setBorderColor('white')
    nose_shine.moveTo(-4, -123)
    dora.add(nose_shine)

    nose_line = Path(Point(0, -105), Point(0, -45))
    nose_line.setBorderWidth(2)
    nose_line.setBorderColor('black')
    dora.add(nose_line)

    mouth = Polygon(Point(-40, -85), Point(40, -85), Point(0, -45))
    mouth.setFillColor((255, 0, 40))
    mouth.setBorderColor('black')
    mouth.setBorderWidth(2)
    dora.add(mouth)

    tongue = Ellipse(35, 18)
    tongue.setFillColor((255, 140, 70))
    tongue.setBorderColor((220, 100, 60))
    tongue.setBorderWidth(1.5)
    tongue.moveTo(0, -65)
    dora.add(tongue)

    for y in [-120, -108, -96]:
        whisker = Path(Point(-12, y), Point(-62, y))
        whisker.setBorderWidth(2)
        whisker.setBorderColor('black')
        dora.add(whisker)

    for y in [-120, -108, -96]:
        whisker = Path(Point(12, y), Point(62, y))
        whisker.setBorderWidth(2)
        whisker.setBorderColor('black')
        dora.add(whisker)

    arm_l = Ellipse(24, 70)
    arm_l.setFillColor((0, 170, 255))
    arm_l.setBorderColor('black')
    arm_l.setBorderWidth(1.5)
    arm_l.moveTo(-65, -5)
    arm_l.rotate(-35)
    dora.add(arm_l)

    hand_l = Circle(19)
    hand_l.setFillColor('white')
    hand_l.setBorderColor('black')
    hand_l.setBorderWidth(1.5)
    hand_l.moveTo(-90, -48)
    dora.add(hand_l)

    arm_r = Ellipse(24, 60)
    arm_r.setFillColor((0, 170, 255))
    arm_r.setBorderColor('black')
    arm_r.setBorderWidth(1.5)
    arm_r.moveTo(66, 12)
    arm_r.rotate(-30)
    dora.add(arm_r)

    hand_r = Circle(19)
    hand_r.setFillColor('white')
    hand_r.setBorderColor('black')
    hand_r.setBorderWidth(1.5)
    hand_r.moveTo(90, 38)
    dora.add(hand_r)

    leg_l = Ellipse(32, 44)
    leg_l.setFillColor((0, 170, 255))
    leg_l.setBorderColor('black')
    leg_l.setBorderWidth(1.5)
    leg_l.moveTo(-28, 78)
    dora.add(leg_l)

    foot_l = Ellipse(46, 20)
    foot_l.setFillColor('white')
    foot_l.setBorderColor('black')
    foot_l.setBorderWidth(1.5)
    foot_l.moveTo(-30, 102)
    dora.add(foot_l)

    leg_r = Ellipse(32, 44)
    leg_r.setFillColor((0, 170, 255))
    leg_r.setBorderColor('black')
    leg_r.setBorderWidth(1.5)
    leg_r.moveTo(28, 78)
    dora.add(leg_r)

    foot_r = Ellipse(46, 20)
    foot_r.setFillColor('white')
    foot_r.setBorderColor('black')
    foot_r.setBorderWidth(1.5)
    foot_r.moveTo(30, 102)
    dora.add(foot_r)

    dora.moveTo(START_X, START_Y)

    heli = Layer()
    pole = Rectangle(8, 38)
    pole.setFillColor((255, 215, 0))
    pole.setBorderColor('black')
    pole.moveTo(0, 5)
    heli.add(pole)

    hub = Circle(8)
    hub.setFillColor((255, 215, 0))
    hub.setBorderColor('black')
    hub.moveTo(0, -15)
    heli.add(hub)

    blade_l = Ellipse(70, 14)
    blade_l.setFillColor((220, 180, 0))
    blade_l.setBorderColor('black')
    blade_l.moveTo(-38, -15)
    heli.add(blade_l)

    blade_r = Ellipse(70, 14)
    blade_r.setFillColor((220, 180, 0))
    blade_r.setBorderColor('black')
    blade_r.moveTo(38, -15)
    heli.add(blade_r)

    heli.moveTo(START_X, START_Y - 205)

    return dora, heli


def draw_dorami():
    # 도라미 캐릭터 생성
    dorami = Layer()

    # 머리 리본
    ribbon_l = Polygon(Point(-20, -170), Point(-70, -210), Point(-10, -220))
    ribbon_l.setFillColor('red')
    ribbon_l.setBorderColor('black')
    ribbon_l.setBorderWidth(2)
    dorami.add(ribbon_l)

    ribbon_r = Polygon(Point(20, -170), Point(70, -210), Point(10, -220))
    ribbon_r.setFillColor('red')
    ribbon_r.setBorderColor('black')
    ribbon_r.setBorderWidth(2)
    dorami.add(ribbon_r)

    # 몸통 구성
    DORAMI_YELLOW = (255, 215, 0)
    body = Ellipse(100, 115)
    body.setFillColor(DORAMI_YELLOW)
    body.setBorderColor('black')
    body.setBorderWidth(2)
    body.moveTo(0, 15)
    dorami.add(body)

    belly = Ellipse(78, 82)
    belly.setFillColor('white')
    belly.setBorderColor('black')
    belly.setBorderWidth(1.5)
    belly.moveTo(0, 35)
    dorami.add(belly)

    pocket = Ellipse(58, 34)
    pocket.setFillColor('white')
    pocket.setBorderColor('black')
    pocket.setBorderWidth(1.5)
    pocket.moveTo(0, 58)
    dorami.add(pocket)

    collar = Rectangle(88, 12)
    collar.setFillColor('blue')
    collar.setBorderColor('black')
    collar.setBorderWidth(1.5)
    collar.moveTo(0, -38)
    dorami.add(collar)

    bell = Circle(14)
    bell.setFillColor((255, 215, 0))
    bell.setBorderColor('black')
    bell.setBorderWidth(1.5)
    bell.moveTo(0, -25)
    dorami.add(bell)

    bell_inner = Circle(4)
    bell_inner.setFillColor('black')
    bell_inner.moveTo(0, -21)
    dorami.add(bell_inner)

    # 머리 구성
    head = Circle(78)
    head.setFillColor(DORAMI_YELLOW)
    head.setBorderColor('black')
    head.setBorderWidth(2)
    head.moveTo(0, -110)
    dorami.add(head)

    face = Ellipse(118, 108)
    face.setFillColor('white')
    face.setBorderColor('black')
    face.setBorderWidth(1.8)
    face.moveTo(0, -98)
    dorami.add(face)

    # 눈
    eye_l = Ellipse(32, 42)
    eye_l.setFillColor('white')
    eye_l.setBorderColor('black')
    eye_l.setBorderWidth(1.5)
    eye_l.moveTo(-18, -155)
    dorami.add(eye_l)

    eye_r = Ellipse(32, 42)
    eye_r.setFillColor('white')
    eye_r.setBorderColor('black')
    eye_r.setBorderWidth(1.5)
    eye_r.moveTo(18, -155)
    dorami.add(eye_r)

    pupil_l = Ellipse(10, 16)
    pupil_l.setFillColor('black')
    pupil_l.moveTo(-10, -152)
    dorami.add(pupil_l)

    pupil_r = Ellipse(10, 16)
    pupil_r.setFillColor('black')
    pupil_r.moveTo(10, -152)
    dorami.add(pupil_r)

    shine_l = Circle(3)
    shine_l.setFillColor('white')
    shine_l.setBorderColor('white')
    shine_l.moveTo(-8, -156)
    dorami.add(shine_l)

    shine_r = Circle(3)
    shine_r.setFillColor('white')
    shine_r.setBorderColor('white')
    shine_r.moveTo(12, -156)
    dorami.add(shine_r)

    # 코 및 입
    nose = Circle(13)
    nose.setFillColor((255, 105, 180))
    nose.setBorderColor('black')
    nose.setBorderWidth(1.5)
    nose.moveTo(0, -118)
    dorami.add(nose)

    nose_shine = Circle(4)
    nose_shine.setFillColor('white')
    nose_shine.setBorderColor('white')
    nose_shine.moveTo(-4, -123)
    dorami.add(nose_shine)

    nose_line = Path(Point(0, -105), Point(0, -45))
    nose_line.setBorderWidth(2)
    nose_line.setBorderColor('black')
    dorami.add(nose_line)

    mouth = Polygon(Point(-40, -85), Point(40, -85), Point(0, -45))
    mouth.setFillColor((255, 0, 40))
    mouth.setBorderColor('black')
    mouth.setBorderWidth(2)
    dorami.add(mouth)

    tongue = Ellipse(35, 18)
    tongue.setFillColor((255, 140, 70))
    tongue.setBorderColor((220, 100, 60))
    tongue.setBorderWidth(1.5)
    tongue.moveTo(0, -65)
    dorami.add(tongue)

    # 수염
    for y in [-120, -108, -96]:
        whisker = Path(Point(-12, y), Point(-52, y))
        whisker.setBorderWidth(1.5)
        whisker.setBorderColor('black')
        dorami.add(whisker)

    for y in [-120, -108, -96]:
        whisker = Path(Point(12, y), Point(52, y))
        whisker.setBorderWidth(1.5)
        whisker.setBorderColor('black')
        dorami.add(whisker)

    # 팔다리
    arm_l = Ellipse(24, 70)
    arm_l.setFillColor(DORAMI_YELLOW)
    arm_l.setBorderColor('black')
    arm_l.setBorderWidth(1.5)
    arm_l.moveTo(-65, -5)
    arm_l.rotate(-35)
    dorami.add(arm_l)

    hand_l = Circle(19)
    hand_l.setFillColor('white')
    hand_l.setBorderColor('black')
    hand_l.setBorderWidth(1.5)
    hand_l.moveTo(-90, -48)
    dorami.add(hand_l)

    arm_r = Ellipse(24, 60)
    arm_r.setFillColor(DORAMI_YELLOW)
    arm_r.setBorderColor('black')
    arm_r.setBorderWidth(1.5)
    arm_r.moveTo(66, 12)
    arm_r.rotate(-30)
    dorami.add(arm_r)

    hand_r = Circle(19)
    hand_r.setFillColor('white')
    hand_r.setBorderColor('black')
    hand_r.setBorderWidth(1.5)
    hand_r.moveTo(90, 38)
    dorami.add(hand_r)

    leg_l = Ellipse(32, 44)
    leg_l.setFillColor(DORAMI_YELLOW)
    leg_l.setBorderColor('black')
    leg_l.setBorderWidth(1.5)
    leg_l.moveTo(-28, 78)
    dorami.add(leg_l)

    foot_l = Ellipse(46, 20)
    foot_l.setFillColor('white')
    foot_l.setBorderColor('black')
    foot_l.setBorderWidth(1.5)
    foot_l.moveTo(-30, 102)
    dorami.add(foot_l)

    leg_r = Ellipse(32, 44)
    leg_r.setFillColor(DORAMI_YELLOW)
    leg_r.setBorderColor('black')
    leg_r.setBorderWidth(1.5)
    leg_r.moveTo(28, 78)
    dorami.add(leg_r)

    foot_r = Ellipse(46, 20)
    foot_r.setFillColor('white')
    foot_r.setBorderColor('black')
    foot_r.setBorderWidth(1.5)
    foot_r.moveTo(30, 102)
    dorami.add(foot_r)

    return dorami


def show_animation():
    canvas = Canvas(CANVAS_W, CANVAS_H, SKY_BLUE, "Doraemon & Dorami")

    # 배경 구름
    for cx, cy, rx, ry in [(90, 90, 50, 30), (390, 100, 55, 32), (150, 320, 40, 25)]:
        cloud = Ellipse(rx * 2, ry * 2)
        cloud.setFillColor('white')
        cloud.setBorderColor('white')
        cloud.moveTo(cx, cy)
        canvas.add(cloud)

    # 지면 생성
    ground = Rectangle(CANVAS_W, 60)
    ground.setFillColor((60, 180, 60))
    ground.setBorderColor((60, 140, 60))
    ground.moveTo(CANVAS_W // 2, CANVAS_H - 20)
    canvas.add(ground)

    dora, heli = draw_obj()
    canvas.add(dora)
    canvas.add(heli)

    time.sleep(1)

    # 도라에몽 비행
    for i in range(160):
        if i > 40:
            dora.move(0, -3.0)
            heli.move(0, -3.0)
        time.sleep(0.02)

    for i in range(100):
        dora.move(1.6, -3.6)
        heli.move(1.6, -3.6)
        time.sleep(0.025)
        if dora.getReferencePoint().getY() < -120:
            break

    # 비행 종료 및 호출 대사
    end_text = Text("도라에몽! 이제 내려와!", 24)
    end_text.setFontColor('blue')
    end_text.moveTo(CANVAS_W // 2, CANVAS_H // 2)
    canvas.add(end_text)
    time.sleep(1.0)
    canvas.remove(end_text)

    drop_x = 400
    dora.moveTo(drop_x, -50)
    heli.moveTo(drop_x, -50 - 205)

    # 하강 애니메이션
    total_rotation = 0
    heli_total_rotation = 0
    for i in range(200):
        rot_amount = 15
        dora.rotate(rot_amount)
        heli.rotate(-25)
        total_rotation += rot_amount
        heli_total_rotation -= 25

        dy = 0.08 * i
        dx = -0.7

        dora.move(dx, dy)
        heli.move(dx, dy)

        if dora.getReferencePoint().getY() >= 438:
            break
        time.sleep(0.02)

    # 착륙 충격
    for _ in range(15):
        dora.move(4, 0)
        heli.move(4, 0)
        time.sleep(0.015)
        dora.move(-4, 0)
        heli.move(-4, 0)
        time.sleep(0.015)

    # 대화 진행
    land_text = Text("콰당! 결국 돌아왔다!", 28)
    land_text.setFontColor('red')
    land_text.moveTo(CANVAS_W // 2, 150)
    canvas.add(land_text)
    time.sleep(1.5)
    canvas.remove(land_text)

    land2_text = Text("도라에몽, 괜찮아?", 28)
    land2_text.setFontColor('blue')
    land2_text.moveTo(CANVAS_W // 2, 150)
    canvas.add(land2_text)
    time.sleep(1.5)
    canvas.remove(land2_text)

    # 착지 후 자세 정렬
    current_angle = total_rotation % 360
    heli_current_angle = heli_total_rotation % 360
    steps = 15
    for _ in range(steps):
        dora.rotate(-current_angle / steps)
        heli.rotate(-heli_current_angle / steps)
        time.sleep(0.03)

    dora_x = dora.getReferencePoint().getX()
    dora.moveTo(dora_x, 438)
    heli.moveTo(dora_x, 438 - 205)
    time.sleep(0.5)

    reply_text = Text("응, 괜찮아!", 28)
    reply_text.setFontColor('red')
    reply_text.moveTo(CANVAS_W // 2, 150)
    canvas.add(reply_text)
    time.sleep(1.5)
    canvas.remove(reply_text)

    final_text = Text("이제 안 날아갈래!", 28)
    final_text.setFontColor('red')
    final_text.moveTo(CANVAS_W // 2, 150)
    canvas.add(final_text)
    time.sleep(1.5)
    canvas.remove(final_text)

    # 도라미 등장
    dorami = draw_dorami()
    dorami.moveTo(-120, 438)
    canvas.add(dorami)

    target_x = dora_x - 140
    walk_frames = 60
    dx_d = (target_x - (-120)) / walk_frames

    for i in range(walk_frames):
        if i % 4 < 2:
            dy_d = -3
        else:
            dy_d = 3
        dorami.move(dx_d, dy_d)
        time.sleep(0.03)

    # 도라미 대사
    dorami_text = Text("오빠!대나무 헬리콥터 내놔!", 26)
    dorami_text.setFontColor((255, 105, 180))
    dorami_text.moveTo(target_x + 10, 150)
    canvas.add(dorami_text)
    time.sleep(3)
    canvas.remove(dorami_text)

    # 헬리콥터 뺏기
    dora_text = Text("엑?! 안 돼!", 26)
    dora_text.setFontColor('blue')
    dora_text.moveTo(dora_x, 150)
    canvas.add(dora_text)
    time.sleep(1)
    canvas.remove(dora_text)

    frames = 30
    move_x = -140 / (frames * 2)

    for _ in range(frames):
        heli.move(move_x, -2)
        heli.rotate(30)
        time.sleep(0.02)

    for _ in range(frames):
        heli.move(move_x, 2)
        heli.rotate(30)
        time.sleep(0.02)

    # 도라미 퇴장
    dorami_bye = Text("후후... 난 가볼게!", 26)
    dorami_bye.setFontColor((255, 105, 180))
    dorami_bye.moveTo(target_x, 150)
    canvas.add(dorami_bye)
    time.sleep(1.5)
    canvas.remove(dorami_bye)

    for i in range(190):
        dorami.move(0, -3)
        heli.move(0, -3)
        time.sleep(0.02)

    # 도라에몽 반응
    final_dora_text = Text("내..내 헬리콥터가..!", 28)
    final_dora_text.setFontColor('blue')
    final_dora_text.moveTo(dora_x, 150)
    canvas.add(final_dora_text)

    for _ in range(5):
        dora.move(2, 0)
        time.sleep(0.05)
        dora.move(-2, 0)
        time.sleep(0.05)
    time.sleep(1.5)
    canvas.remove(final_dora_text)

    # 어디로든 문 연출
    idea_text = Text("흥! 나한텐 '어디로든 문'이 있지!", 24)
    idea_text.setFontColor('blue')
    idea_text.moveTo(CANVAS_W // 2, 150)
    canvas.add(idea_text)
    time.sleep(1.5)
    canvas.remove(idea_text)

    door = Layer()
    door_hole = Rectangle(120, 190)
    door_hole.setFillColor((40, 40, 40))
    door_hole.moveTo(0, -95)
    door.add(door_hole)

    door_panel = Rectangle(120, 190)
    door_panel.setFillColor((255, 105, 180))
    door_panel.setBorderColor('black')
    door_panel.setBorderWidth(2)
    door_panel.moveTo(-120, -95)
    door.add(door_panel)

    knob = Circle(7)
    knob.setFillColor('yellow')
    knob.setBorderColor('black')
    knob.moveTo(-70, -95)
    door.add(knob)

    frame_left = Rectangle(15, 205)
    frame_left.setFillColor((255, 105, 180))
    frame_left.setBorderColor('black')
    frame_left.moveTo(-67.5, -102.5)
    door.add(frame_left)

    frame_right = Rectangle(15, 205)
    frame_right.setFillColor((255, 105, 180))
    frame_right.setBorderColor('black')
    frame_right.moveTo(67.5, -102.5)
    door.add(frame_right)

    frame_top = Rectangle(150, 15)
    frame_top.setFillColor((255, 105, 180))
    frame_top.setBorderColor('black')
    frame_top.moveTo(0, -212.5)
    door.add(frame_top)

    door.moveTo(target_x, 438 + 20)
    canvas.add(door)

    canvas.remove(dora)
    canvas.add(dora)

    for _ in range(3):
        door.move(0, -3)
        time.sleep(0.05)
        door.move(0, 3)
        time.sleep(0.05)

    time.sleep(0.5)

    walk_frames = 50
    dora_step_x = (target_x - dora_x) / walk_frames

    for i in range(walk_frames):
        if i % 4 < 2:
            dy = -4
        else:
            dy = 4
        dora.move(dora_step_x, dy)
        time.sleep(0.03)

    canvas.remove(dora)
    time.sleep(1)

    #마무리 멘트
    the_end_text = Text("끝! 감사합니다!", 32)
    the_end_text.setFontColor('white')
    the_end_text.moveTo(CANVAS_W // 2, CANVAS_H // 2)
    canvas.add(the_end_text)
    time.sleep(3)


if __name__ == '__main__':
    show_animation()

