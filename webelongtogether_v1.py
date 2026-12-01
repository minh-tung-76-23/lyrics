import os
from animation_plus import *

# Chỉnh lệch toàn bài: chữ ra SỚM hơn nhạc -> tăng OFFSET (vd 0.2), TRỄ -> giảm
OFFSET = 0.0
# True = chữ màu, False = chữ trắng
COLOR = True
set_color(COLOR)
# True = tô vàng tên riêng (từ viết hoa giữa câu)
ACCENT = False
set_accent(ACCENT)
# True = hiện chữ ký Shinn🐣 ở đầu (và sau [clear])
SIGN = False

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7518995321020632328.mp3'), offset=OFFSET)

LINES = [
    [('Giống', 0.0), ('như', 0.56), ('một', 0.9), ('gã', 1.14), ('điên', 1.46)],
    [('Vì', 1.74), ('trót', 1.96), ('yêu', 2.38), ('một', 2.56), ('người', 2.88)],
    [('Nguyện', 3.28), ('phá', 3.72), ('tan', 3.96), ('mọi', 4.18), ('thứ', 4.42)],
    [('Chỉ', 4.72), ('cần', 5.0), ('thấy', 5.32), ('em', 6.1), ('cười', 6.92)],
    [('Mỗi', 7.62), ('giây', 8.56), ('mỗi', 9.36), ('giờ', 10.28)],
    [('Dù', 11.74), ('đường', 12.66), ('em', 12.9), ('đi', 13.14), ('khó', 13.46), ('đến', 14.42), ('mấy', 15.16)],
    [('Dặn', 15.74), ('lòng', 16.06), ('anh', 16.2), ('vẫn', 16.44), ('mãi', 16.92), ('ở', 17.78), ('đây', 18.54)],
    [('Lưu', 19.06), ('giữ', 19.36), ('em', 19.6), ('trong', 19.78), ('bộ', 19.96), ('nhớ', 20.16), ('đầy', 21.04)],
    [('Mỗi', 21.84), ('ngày', 22.54)],
    [('Cause', 22.92), ('we', 23.44), ('belong', 23.84), ('together', 24.54)],
]
ENDS = [1.74, 3.28, 4.72, 7.62, 11.74, 15.74, 19.06, 21.84, 23.08, 25.18]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Giống như một gã điên   [glitch: từ "điên"]
    sync_words(song, LINES[0], min(ENDS[0], LINES[1][0][1] - 0.3), mode='glitch', palette='hong')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.3, breathe, palette='hong')
    gradient_fade_out('' + text(LINES[0]), 0.25, palette='hong')

    # Vì trót yêu một người   [spotlight: từ "một người"]
    sync_words(song, LINES[1], ENDS[1], mode='spotlight', palette='hong')
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, heartbeat, palette='hong')
    newline()

    # Nguyện phá tan mọi thứ   [words: fast]
    sync_words(song, LINES[2], ENDS[2], mode='words', palette='tim')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, shine, palette='tim')
    newline()

    # Chỉ cần thấy em cười   [reveal: slow]
    sync_words(song, LINES[3], ENDS[3], mode='reveal', palette='tim')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Mỗi giây mỗi giờ   [fadein: bạn chọn]
    sync_words(song, LINES[4][0:2], LINES[4][2][1] - 0.05, mode='fadein', palette='bien', indent=4)
    c = 4 + text_width(text(LINES[4][0:2])) + 1
    sync_words(song, LINES[4][2:4], min(ENDS[4], LINES[5][0][1] - 0.3), mode='fadein', palette='bien', indent=c, keep_left=True)
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.3, breathe, palette='bien', indent=4)
    dissolve_out('    ' + text(LINES[4]), 0.25, palette='bien')

    # Dù đường em đi khó đến mấy   [letters: bạn chọn]
    sync_words(song, LINES[5][0:4], LINES[5][4][1] - 0.05, mode='letters', palette='bien')
    c = 0 + text_width(text(LINES[5][0:4])) + 1
    sync_words(song, LINES[5][4:7], ENDS[5], mode='words', palette='bien', indent=c, keep_left=True)
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Dặn lòng anh vẫn mãi ở đây   [letters: bạn chọn]
    sync_words(song, LINES[6][0:4], LINES[6][4][1] - 0.05, mode='letters', palette='hoanghon')
    c = 0 + text_width(text(LINES[6][0:4])) + 1
    sync_words(song, LINES[6][4:7], ENDS[6], mode='words', palette='hoanghon', indent=c, keep_left=True)
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Lưu giữ em trong bộ nhớ đầy   [mist: từ "nhớ"]
    sync_words(song, LINES[7], ENDS[7], mode='mist', palette='hoanghon')
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='hoanghon')
    newline()

    # Mỗi ngày   [words: bạn chọn]
    sync_words(song, LINES[8], min(ENDS[8], LINES[9][0][1] - 0.3), mode='words', palette='bac', indent=8)
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.3, breathe, palette='bac', indent=8)
    center_out('        ' + text(LINES[8]), 0.25, palette='bac')

    # Cause we belong together   [showtime: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='showtime', palette='bac', indent=4)
    hold(song, text(LINES[9]), ENDS[9] + 1.5, heartbeat, palette='bac', indent=4)
    newline()

    print('\n')
    song.at(26.78)
    song.stop(1.5)  # hết đoạn -> giảm dần rồi tắt nhạc
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
