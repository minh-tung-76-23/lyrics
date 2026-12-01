import os
from animation_plus import *

# Chỉnh lệch toàn bài: chữ ra SỚM hơn nhạc -> tăng OFFSET (vd 0.2), TRỄ -> giảm
OFFSET = 0.0
# True = chữ màu, False = chữ trắng
COLOR = 0
set_color(COLOR)
# True = tô vàng tên riêng (từ viết hoa giữa câu)
ACCENT = False
set_accent(ACCENT)
# True = hiện chữ ký Shinn🐣 ở đầu (và sau [clear])
SIGN = False

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7711047415087861000.mp3'), offset=OFFSET)

LINES = [
    [('Từng', 0.0), ('hứa', 0.5), ('bao', 0.84), ('nhiêu', 1.0), ('câu', 1.26)],
    [('Giờ', 2.18), ('cũng', 2.5), ('không', 2.64), ('bên', 3.0), ('nhau', 3.26)],
    [('Chẳng', 3.72), ('biết', 4.54), ('hôm', 4.76), ('chia', 5.0), ('tay', 5.2)],
    [('Em', 5.6), ('đã', 6.06), ('ngồi', 6.24), ('khóc', 6.46), ('trong', 6.72), ('bao', 6.98), ('lâu', 7.28)],
    [('Lúc', 8.4), ('đó', 8.76), ('đủ', 9.08), ('can', 9.26), ('đảm', 10.2), ('đâu', 10.34), ('mà', 10.9), ('nhìn', 11.0), ('lại', 11.26)],
    [('Cố', 12.5), ('gắng', 13.04), ('hết', 13.28), ('bao', 13.5), ('nhiêu', 13.82)],
    [('Và', 14.2), ('cũng', 14.32), ('xa', 14.5), ('nhau', 14.78), ('mãi🩶', 15.1)],
    [('Đã', 23.52), ('hơn', 24.1), ('một', 24.68), ('năm', 25.38), ('trôi', 26.0), ('qua', 26.32)],
    [('Mà', 26.7), ('mẹ', 27.38), ('vẫn', 27.64), ('thế', 28.12), ('cứ', 28.18), ('tiếc', 28.44), ('đôi', 28.46), ('ta', 28.48)],
    [('Xoá', 28.5), ('cả', 29.0), ('hình', 29.8), ('xăm', 30.08), ('trên', 30.24), ('da', 30.58)],
    [('Chuyện', 31.18), ('tình', 31.58), ('mình', 31.82), ('cũng', 32.08), ('chẳng', 32.38), ('thể', 32.58), ('phôi', 32.84), ('pha', 33.06)],
    [('Chắc', 33.34), ('cũng', 33.62), ('đã', 33.88), ('lâu', 34.16)],
    [('Anh', 34.66), ('không', 35.12), ('muốn', 35.5), ('say', 35.9), ('mà', 36.4)],
    [('Cuối', 36.96), ('cùng', 37.64), ('là', 37.94), ('hôm', 38.18), ('nay', 38.58)],
    [('Anh', 38.82), ('lại', 39.02), ('nhớ', 39.14), ('tới', 39.56), ('em', 39.92)],
]
ENDS = [2.18, 3.72, 5.6, 7.78, 11.74, 14.2, 19.7, 26.7, 28.78, 31.18, 33.34, 34.66, 36.96, 38.82, 41.2]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Từng hứa bao nhiêu câu   [words: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='words', palette='vang')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Giờ cũng không bên nhau   [fadein: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='fadein', palette='vang')
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Chẳng biết hôm chia tay   [split: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='split', palette='vang')
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Em đã ngồi khóc trong bao lâu   [drop: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='drop', palette='vang')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Lúc đó đủ can đảm đâu mà nhìn lại   [words: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='words', palette='vang')
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Cố gắng hết bao nhiêu   [letters: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='letters', palette='vang')
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Và cũng xa nhau mãi🩶   [mist: bạn chọn]
    sync_words(song, LINES[6], LINES[6][-1][1] + 0.6, mode='mist', palette='vang', indent=4)
    trailing_dots(song, text(LINES[6]), ENDS[6], palette='vang', indent=4)
    newline()

    newline()  # hết đoạn

    song.at(LINES[7][0][1] - 0.15)
    clear_screen(keep_signature=SIGN)  # [clear] -> xoá màn hình, chạy lại từ dòng đầu

    # Đã hơn một năm trôi qua   [words: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Mà mẹ vẫn thế cứ tiếc đôi ta   [karaoke: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='karaoke', palette='vang')
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Xoá cả hình xăm trên da   [scramble: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='scramble', palette='vang', indent=4)
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Chuyện tình mình cũng chẳng thể phôi pha   [words: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='words', palette='vang')
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Chắc cũng đã lâu   [letters: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='letters', palette='vang', indent=4)
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Anh không muốn say mà   [ripple: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='ripple', palette='vang', indent=8)
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.1, breathe, palette='vang', indent=8)
    newline()

    # Cuối cùng là hôm nay   [starfall: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='starfall', palette='vang')
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Anh lại nhớ tới em   [mist: bạn chọn]
    sync_words(song, LINES[14], LINES[14][-1][1] + 0.6, mode='mist', palette='vang', indent=8)
    trailing_dots(song, text(LINES[14]), ENDS[14], palette='vang', indent=8)
    hold(song, with_dots(text(LINES[14])), ENDS[14] + 4.5, breathe, palette='vang', indent=8)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
