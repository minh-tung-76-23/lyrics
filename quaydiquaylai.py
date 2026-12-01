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

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7593372900896378130.mp3'), offset=OFFSET)

LINES = [
    [('Biết', 0.0), ('trước', 0.38), ('là', 0.56), ('sẽ', 0.68), ('đau', 0.86)],
    [('Nhưng', 1.02), ('cứ', 1.16), ('lao', 1.32), ('vào', 1.64)],
    [('Chỉ', 1.94), ('có', 2.46), ('tổn', 2.62), ('thương', 2.86), ('cho', 2.96), ('cả', 3.1), ('hai', 3.48)],
    [('Em', 3.84), ('ôm', 4.32), ('chặt', 4.62), ('anh', 4.74)],
    [('Vết', 4.98), ('móng', 5.1), ('tay', 5.34), ('cào', 5.6)],
    [('Tất', 5.96), ('cả', 6.44), ('nằm', 6.58), ('hết', 6.76), ('trên', 6.94), ('bả', 7.1), ('vai', 7.24), ('Vai', 7.78)],
    [('Đã', 8.18), ('kiếm', 8.34), ('tìm', 8.54), ('bất', 8.82), ('cứ', 8.98), ('nơi', 9.24), ('nào', 9.64)],
    [('Điên', 9.92), ('như', 10.24), ('là', 10.46), ('em', 10.7), ('chẳng', 10.9), ('có', 11.08), ('ai', 11.26)],
    [('Nhìn', 11.82), ('vào', 12.2), ('mọi', 12.42), ('người', 12.52), ('chẳng', 12.66), ('muốn', 12.92), ('khuyên', 13.14), ('đâu', 13.58)],
    [('Một', 13.86), ('vòng', 14.18), ('rồi', 14.38), ('lại', 14.48), ('về', 14.72), ('kế', 14.86), ('bên', 15.1), ('nhau', 15.5)],
    [('oohhhhh', 15.94)],
]
ENDS = [1.02, 1.94, 3.84, 4.98, 5.96, 8.18, 9.92, 11.82, 13.86, 15.94, 16.18]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Biết trước là sẽ đau   [words: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='words', palette='hong')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, breathe, palette='hong')
    newline()

    # Nhưng cứ lao vào   [slide: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='slide', palette='hong', indent=4)
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='hong', indent=4)
    newline()

    # Chỉ có tổn thương cho cả hai   [drop: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='drop', palette='tim')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, shine, palette='tim')
    newline()

    # Em ôm chặt anh   [converge: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='converge', palette='tim')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Vết móng tay cào   [glitch: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='glitch', palette='bien', indent=4)
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, shine, palette='bien', indent=4)
    newline()

    # Tất cả nằm hết trên bả vai Vai   [karaoke: bạn chọn]
    sync_words(song, LINES[5][0:7], LINES[5][7][1] - 0.05, mode='karaoke', palette='bien')
    c = 0 + text_width(text(LINES[5][0:7])) + 1   # phần đệm
    sync_words(song, LINES[5][7:], ENDS[5], mode='fadein', palette='bac', indent=c, keep_left=True)
    song.at(LINES[6][0][1] - 0.35)
    echo_out(text(LINES[5][7:]), c, 0.3)
    newline()

    # Đã kiếm tìm bất cứ nơi nào   [spotlight: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='spotlight', palette='hoanghon')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Điên như là em chẳng có ai   [shake: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='shake', palette='hoanghon', indent=4)
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='hoanghon', indent=4)
    newline()

    # Nhìn vào mọi người chẳng muốn khuyên đâu   [reveal: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='reveal', palette='bac')
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, shine, palette='bac')
    newline()

    # Một vòng rồi lại về kế bên nhau   [comet: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='comet', palette='bac', indent=4)
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.1, breathe, palette='bac', indent=4)
    newline()

    # oohhhhh   [mist: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='mist', palette='vang', indent=16)
    hold(song, text(LINES[10]), ENDS[10] + 1.5, heartbeat, palette='vang', indent=16)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
