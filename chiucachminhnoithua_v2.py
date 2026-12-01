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

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7681710823588285714.mp3'), offset=OFFSET)

LINES = [
    [('Mm,', 0.0), ('vậy', 0.0), ('đi', 0.88)],
    [('Nếu', 1.94), ('như', 2.1), ('đã', 2.32), ('không', 2.46), ('thành', 2.68), ('đôi', 2.9)],
    [('Đành', 3.46), ('thôi', 3.92)],
    [('Vậy', 4.94), ('giờ', 5.24), ('bọn', 5.4), ('mình', 5.66), ('cũng', 5.8), ('đã', 6.02), ('yêu', 6.38), ('nhau', 6.58), ('xong', 6.9), ('rồi', 7.42)],
    [('Đã', 7.9), ('từng', 8.34), ('là', 8.54), ('một', 8.72), ('tình', 8.94), ('yêu', 9.12)],
    [('Đẹp', 9.5), ('nhất', 9.76), ('trên', 10.02), ('đời', 10.6)],
    [('Lần', 11.1), ('này', 11.48), ('thì', 11.66), ('anh', 11.84), ('chịu', 12.04), ('thua', 12.28), ('em', 13.08), ('rồi', 13.6)],
    [('Em', 14.22), ('bỏ', 14.7), ('anh', 14.84), ('đi', 14.96), ('ngay', 15.12), ('giữa', 15.36), ('đêm', 16.34), ('tối', 16.7)],
    [('Từng', 17.68), ('giọt', 18.06), ('nước', 18.32), ('mắt', 18.48), ('anh', 18.64), ('chợt', 18.86), ('tuôn', 19.2)],
    [('Một', 19.56), ('người', 19.88), ('nắm', 20.02), ('một', 20.2), ('người', 20.4), ('buông', 20.6)],
    [('I', 21.04), ('told', 21.48), ('you', 21.58), ('that', 21.78), ('never', 21.94), ('leave', 22.34), ('me', 22.74), ('alone', 23.12)],
    [('Lần', 23.5), ('này', 23.92), ('thì', 24.12), ('anh', 24.34), ('chịu', 24.52), ('thua', 24.82), ('em', 25.62), ('rồi', 26.04)],
    [('Chẳng', 26.64), ('có', 27.08), ('cơ', 27.26), ('hội', 27.46), ('nào', 27.64), ('nữa', 27.84), ('em', 28.8), ('ơi', 29.28)],
    [('Giá', 30.36), ('mà', 30.36), ('em', 31.67), ('cũng', 32.1), ('yêu', 32.32), ('anh', 33.42), ('nhiều', 33.88)],
    [('I', 35.18), ('told', 35.58), ('you', 35.66), ('that', 35.8), ('never', 36.04), ('leave', 36.3), ('me', 36.36), ('alone', 36.36)],
]
ENDS = [1.66, 3.46, 4.94, 7.9, 9.5, 11.1, 14.22, 17.68, 19.56, 21.04, 23.5, 26.64, 30.36, 34.78, 36.66]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Mm, vậy đi   [fadein: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='fadein', palette='hong', indent=8)
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.3, breathe, palette='hong', indent=8)
    gradient_fade_out('        ' + text(LINES[0]), 0.25, palette='hong')

    # Nếu như đã không thành đôi   [split: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='split', palette='hong')
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.3, breathe, palette='hong')
    dissolve_out('' + text(LINES[1]), 0.25, palette='hong')

    # Đành thôi   [mist: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='mist', palette='tim', indent=8)
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, shine, palette='tim', indent=8)
    newline()

    # Vậy giờ bọn mình cũng đã yêu nhau xong rồi   [words: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='words', palette='tim')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, heartbeat, palette='tim')
    newline()

    # Đã từng là một tình yêu   [letters: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='letters', palette='bien')
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.3, breathe, palette='bien')
    center_out('' + text(LINES[4]), 0.25, palette='bien')

    # Đẹp nhất trên đời   [sparkle: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='sparkle', palette='bien', indent=4)
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # Lần này thì anh chịu thua em rồi   [karaoke: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='karaoke', palette='hoanghon')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Em bỏ anh đi ngay giữa đêm tối   [slide: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='slide', palette='hoanghon')
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='hoanghon')
    newline()

    # Từng giọt nước mắt anh chợt tuôn   [drop: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='drop', palette='bac')
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, shine, palette='bac')
    newline()

    # Một người nắm một người buông   [spotlight: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='spotlight', palette='bac')
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.1, breathe, palette='bac')
    newline()

    # I told you that never leave me alone   [typewriter: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='typewriter', palette='vang')
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.3, breathe, palette='vang')
    sweep_out('' + text(LINES[10]), 0.25, palette='vang')

    # Lần này thì anh chịu thua em rồi   [karaoke: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='karaoke', palette='vang')
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.3, breathe, palette='vang')
    drift_out('' + text(LINES[11]), 0.25, palette='vang')

    # Chẳng có cơ hội nào nữa em ơi   [fadein: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='fadein', palette='ngoc')
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.1, shine, palette='ngoc')
    newline()

    # Giá mà em cũng yêu anh nhiều   [mist: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='mist', palette='ngoc')
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.1, heartbeat, palette='ngoc')
    newline()

    # I told you that never leave me alone   [typewriter: bạn chọn]
    sync_words(song, LINES[14], ENDS[14], mode='typewriter', palette='hong')
    hold(song, text(LINES[14]), ENDS[14] + 1.5, heartbeat, palette='hong')
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
