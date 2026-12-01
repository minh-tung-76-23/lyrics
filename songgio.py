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

# Phát nhạc từ giây thứ START của bài
START = 0.0

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7711901509021125894.mp3'), offset=OFFSET)

LINES = [
    [('Nhìn', 0.0), ('về', 0.4), ('anh', 0.68)],
    [('Người', 1.08), ('chẳng', 1.58), ('khiến', 1.92), ('em', 2.48), ('lẻ', 2.86), ('loi', 3.62)],
    [('Người', 5.16), ('thì', 5.7), ('vẫn', 5.8), ('đây', 5.92)],
    [('Người', 6.3), ('thì', 6.56), ('cách', 6.7), ('vạn', 6.9), ('ngàn', 7.08), ('mây', 7.34)],
    [('Không', 7.66), ('say', 8.02), ('không', 8.28), ('về', 8.86)],
    [('Rượu', 10.04), ('nào', 10.8), ('mà', 10.92), ('chả', 11.1), ('đắng', 11.28)],
    [('Đoạn', 11.54), ('đường', 11.74), ('dài', 11.84), ('giờ', 12.04), ('này', 12.18), ('quạnh', 12.34), ('vắng', 12.56)],
    [('Ai', 12.88), ('buông', 13.2), ('câu', 13.52), ('thề', 13.96)],
    [('Chỉ', 15.36), ('còn', 15.86), ('lại', 16.02), ('nỗi', 16.18), ('nhớ', 16.36)],
    [('Ngày', 16.64), ('nào', 16.82), ('chuyện', 16.94), ('tình', 17.12), ('mình', 17.28), ('vụn', 17.46), ('vỡ', 17.7)],
    [('Tơ', 17.92), ('duyên', 18.24), ('lỡ', 18.64), ('làng', 19.0)],
    [('Lùi', 20.76), ('lại', 20.9), ('về', 21.08), ('đằng', 21.24), ('xa', 21.4)],
    [('Cuộc', 21.7), ('đời', 21.96), ('mình', 22.04), ('chẳng', 22.24), ('bằng', 22.42), ('người', 22.52), ('ta', 22.74)],
    [('Tiếng', 23.0), ('lòng', 23.44), ('thở', 23.68), ('than', 24.44)],
]
ENDS = [0.96, 5.16, 6.3, 7.66, 10.04, 11.54, 12.88, 15.36, 16.64, 17.92, 20.76, 21.7, 23.0, 25.26]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    # signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Nhìn về anh   [fadein: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='fadein', palette='vang')
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, breathe, palette='vang')
    newline()

    # Người chẳng khiến em lẻ loi   [words: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    newline()  # hết đoạn

    # Người thì vẫn đây   [words: bạn chọn]
    sync_words(song, LINES[2], ENDS[2], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Người thì cách vạn ngàn mây   [comet: bạn chọn]
    sync_words(song, LINES[3], ENDS[3], mode='comet', palette='vang')
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.3, breathe, palette='vang')
    gradient_fade_out('' + text(LINES[3]), 0.25, palette='vang')

    # Không say không về   [starfall: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='starfall', palette='vang', indent=4)
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Rượu nào mà chả đắng   [words: bạn chọn]
    sync_words(song, LINES[5], ENDS[5], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Đoạn đường dài giờ này quạnh vắng   [comet: bạn chọn]
    sync_words(song, LINES[6], ENDS[6], mode='comet', palette='vang')
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.3, breathe, palette='vang')
    dissolve_out('' + text(LINES[6]), 0.25, palette='vang')

    # Ai buông câu thề   [starfall: bạn chọn]
    sync_words(song, LINES[7], ENDS[7], mode='starfall', palette='vang', indent=4)
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Chỉ còn lại nỗi nhớ   [words: bạn chọn]
    sync_words(song, LINES[8], ENDS[8], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Ngày nào chuyện tình mình vụn vỡ   [comet: bạn chọn]
    sync_words(song, LINES[9], ENDS[9], mode='comet', palette='vang')
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.3, breathe, palette='vang')
    dissolve_out('' + text(LINES[9]), 0.25, palette='vang')

    # Tơ duyên lỡ làng   [starfall: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='starfall', palette='vang', indent=4)
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Lùi lại về đằng xa   [words: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='words', palette='vang', indent=4)
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.1, breathe, palette='vang', indent=4)
    newline()

    # Cuộc đời mình chẳng bằng người ta   [comet: bạn chọn]
    sync_words(song, LINES[12], ENDS[12], mode='comet', palette='vang')
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.3, breathe, palette='vang')
    sweep_out('' + text(LINES[12]), 0.25, palette='vang')

    # Tiếng lòng thở than   [mist: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='mist', palette='vang', indent=4)
    trailing_dots(song, text(LINES[13]), ENDS[13] + 3.0, palette='vang', indent=4)
    hold(song, text(LINES[13]) + '...', ENDS[13] + 4.5, breathe, palette='vang', indent=4)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
