import os
from animation_plus import *

# Chỉnh lệch toàn bài: chữ ra SỚM hơn nhạc -> tăng OFFSET (vd 0.2), TRỄ -> giảm
OFFSET = 0.0
# True = chữ màu, False = chữ trắng
COLOR = 1
set_color(COLOR)
# True = tô vàng tên riêng (từ viết hoa giữa câu)
ACCENT = False
set_accent(ACCENT)

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7517565879773564167.mp3'), offset=OFFSET)

LINES = [
    [('Điều', 0.0), ('anh', 0.36), ('luôn', 0.56), ('giữ', 0.88), ('kín', 1.22), ('trong', 1.68), ('tim', 2.0)],
    [('Thương', 2.56), ('em', 2.92), ('anh', 3.28), ('mãi', 3.48), ('xin', 3.96), ('là', 4.24)],
    [('Điều', 4.5), ('anh', 4.96), ('luôn', 5.18), ('giữ', 5.42), ('kín', 5.78), ('trong', 6.26), ('tim', 6.6)],
    [('Thương', 7.48), ('em', 7.54), ('vì', 7.82), ('thương', 8.02), ('thôi', 8.42), ('mà', 8.98)],
    [('Điều', 9.08), ('anh', 9.54), ('luôn', 9.74), ('giữ', 9.98), ('kín', 10.34), ('trong', 10.84), ('tim', 11.16), ('mình', 11.74)],
    [('Có', 13.44), ('ai', 14.08), ('thương', 14.34), ('lắng', 14.62), ('lo', 14.94), ('cho', 15.32), ('em', 15.98)],
    [('Cho', 19.52), ('em🩶 ', 20.24)],
]
ENDS = [2.56, 4.5, 7.48, 9.08, 12.66, 16.84, 20.96]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    # signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Điều anh luôn giữ kín trong tim   [words: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='words', palette='bien')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.3, breathe, palette='bien')
    gradient_fade_out('' + text(LINES[0]), 0.25, palette='bien')

    # Thương em anh mãi xin là   [bloom: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='bloom', palette='bien', indent=4)
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # Điều anh luôn giữ kín trong tim mình   [words: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='words', palette='bien')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.3, breathe, palette='bien')
    dissolve_out('' + text(LINES[2]), 0.25, palette='bien')

    # Thương em vì thương thôi mà   [bloom: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='bloom', palette='bien', indent=4)
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # Điều anh luôn giữ kín trong tim mình   [words: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='words', palette='bien')
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, breathe, palette='bien')
    newline()

    # Có ai thương lắng lo cho em   [karaoke: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='karaoke', palette='bien', indent=4)
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # Cho em🩶   [fadein: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='fadein', palette='bien', indent=12)
    trailing_dots(song, text(LINES[6]), ENDS[6] + 3.0, palette='bien', indent=12)
    hold(song, text(LINES[6]) + '...', ENDS[6] + 4.5, breathe, palette='bien', indent=12)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
