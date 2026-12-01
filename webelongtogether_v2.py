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
START = 21.92

song = Song(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input/mp3/7518995321020632328.mp3'), offset=OFFSET)

LINES = [
    [('Cause', 22.92), ('we', 23.25), ('belong', 23.7), ('together', 24.47)],
    [('Em', 26.14), ('chẳng', 26.22), ('phải', 26.54), ('là', 26.62), ('good', 26.84), ('girl', 27.24)],
    [('Good', 27.58), ('girl', 27.98)],
    [('Good', 28.22), ('girl', 28.62)],
    [('Anh', 29.02), ('cũng', 29.26), ('chẳng', 29.46), ('phải', 29.72), ('là', 29.9), ('good', 30.14), ('boy', 30.56)],
    [('Good', 30.88), ('boy', 31.36)],
    [('Good', 31.52), ('boy', 31.98)],
    [('Good', 32.96), ('boy', 33.18)],
    [('Thương', 33.36), ('nhau', 33.6), ('thêm', 33.78), ('một', 34.0), ('chút', 34.14)],
    [('Đừng', 34.42), ('xa', 35.14), ('dù', 35.3), ('chỉ', 35.48), ('một', 35.64), ('phút', 35.74)],
    [('Nếu', 36.12), ('trên', 36.9), ('đời', 37.16), ('có', 37.28), ('phép', 37.56), ('màu', 37.76)],
    [('Chính', 38.28), ('xác', 38.58), ('là', 38.82), ('chúng', 39.0), ('ta', 39.3), ('thuộc', 39.42), ('về', 39.6), ('nhau', 39.9)],
    [('Hai', 40.24), ('hai', 40.62), ('hai', 40.74), ('hai', 41.26), ('hai', 41.44), ('hai', 41.7), ('hai', 41.9)],
    [('Hai', 42.06), ('ta', 42.06), ('rất', 42.28), ('xứng', 42.52), ('đôi', 43.02)],
    [('Mãi', 43.52), ('mãi', 43.9), ('mãi', 44.4), ('mãi', 44.72), ('mãi', 45.02), ('mãi', 45.18), ('mãi', 45.26)],
    [('Mãi', 45.3), ('bên', 45.42), ('nhau', 45.66), ('suốt', 45.82), ('đời', 46.24)],
    [('Sai', 46.76), ('sai', 47.16), ('sai', 47.52), ('sai', 47.86), ('sai', 48.06), ('sai', 48.42), ('sai', 48.52)],
    [('Sai', 48.7), ('rồi', 48.7), ('cũng', 48.92), ('thành', 49.18), ('đúng', 49.62)],
    [('Phải', 50.1), ('phải', 50.36), ('phải', 50.63), ('phải', 50.89), ('phải', 51.16), ('phải', 51.42), ('phải', 51.69)],
    [('Phải', 51.95), ('là', 52.25), ('của', 52.55), ('nhau', 52.85), ('thôi💕', 53.15)],
    [('Hai', 53.45), ('hai', 53.67), ('hai', 53.9), ('hai', 54.12), ('hai', 54.35), ('hai', 54.57), ('hai', 54.8)],
    [('Hai', 55.02), ('ta', 55.44), ('rất', 55.58), ('xứng', 55.76), ('đôi', 56.22)],
    [('Mãi', 56.7), ('mãi', 56.95), ('mãi', 57.2), ('mãi', 57.45), ('mãi', 57.7), ('mãi', 57.95), ('mãi', 58.2)],
    [('Mãi', 58.45), ('bên', 58.8), ('nhau', 59.15), ('suốt', 59.5), ('đời', 59.85)],
]
ENDS = [25.18, 27.58, 28.22, 29.02, 30.88, 31.52, 32.6, 33.36, 34.42, 36.12, 38.28, 40.24, 42.06, 43.52, 45.36, 46.76, 48.7, 50.1, 51.95, 53.45, 55.02, 56.7, 58.45, 60.2]

def text(ws):
    return ' '.join(w for w, _ in ws)


hide_cursor()
try:
    print('\n')
    if SIGN:
        signature()  # Shinn🐣 - đổi chữ ở SIGNATURE trong animation_plus.py
    song.play(start=START)

    # Cause we belong together   [showtime: bạn chọn]
    sync_words(song, LINES[0], ENDS[0], mode='showtime', palette='hong', indent=4)
    hold(song, text(LINES[0]), LINES[1][0][1] - 0.1, shine, palette='hong', indent=4)
    newline()

    newline()  # hết đoạn

    # Em chẳng phải là good girl   [words: bạn chọn]
    sync_words(song, LINES[1], ENDS[1], mode='words', palette='tim')
    hold(song, text(LINES[1]), LINES[2][0][1] - 0.1, breathe, palette='tim')
    newline()

    # Good girl   [pop: bạn chọn]
    sync_words(song, LINES[2], min(ENDS[2], LINES[3][0][1] - 0.3), mode='pop', palette='bien', indent=4)
    hold(song, text(LINES[2]), LINES[3][0][1] - 0.3, breathe, palette='bien', indent=4)
    gradient_fade_out('    ' + text(LINES[2]), 0.25, palette='bien')

    # Good girl   [pop: bạn chọn]
    sync_words(song, LINES[3], min(ENDS[3], LINES[4][0][1] - 0.3), mode='pop', palette='bien', indent=4)
    hold(song, text(LINES[3]), LINES[4][0][1] - 0.3, breathe, palette='bien', indent=4)
    dissolve_out('    ' + text(LINES[3]), 0.25, palette='bien')

    # Anh cũng chẳng phải là good boy   [words: bạn chọn]
    sync_words(song, LINES[4], ENDS[4], mode='words', palette='hoanghon')
    hold(song, text(LINES[4]), LINES[5][0][1] - 0.1, shine, palette='hoanghon')
    newline()

    # Good boy   [pop: bạn chọn]
    sync_words(song, LINES[5], min(ENDS[5], LINES[6][0][1] - 0.3), mode='pop', palette='hoanghon', indent=4)
    hold(song, text(LINES[5]), LINES[6][0][1] - 0.3, breathe, palette='hoanghon', indent=4)
    center_out('    ' + text(LINES[5]), 0.25, palette='hoanghon')

    # Good boy   [pop: bạn chọn]
    sync_words(song, LINES[6], min(ENDS[6], LINES[7][0][1] - 0.3), mode='pop', palette='bac', indent=4)
    hold(song, text(LINES[6]), LINES[7][0][1] - 0.3, breathe, palette='bac', indent=4)
    sweep_out('    ' + text(LINES[6]), 0.25, palette='bac')

    # Good boy   [pop: bạn chọn]
    sync_words(song, LINES[7], min(ENDS[7], LINES[8][0][1] - 0.3), mode='pop', palette='bac', indent=4)
    hold(song, text(LINES[7]), LINES[8][0][1] - 0.3, breathe, palette='bac', indent=4)
    drift_out('    ' + text(LINES[7]), 0.25, palette='bac')

    # Thương nhau thêm một chút   [hearts: bạn chọn]
    sync_words(song, LINES[8], min(ENDS[8], LINES[9][0][1] - 0.3), mode='hearts', palette='vang')
    hold(song, text(LINES[8]), LINES[9][0][1] - 0.3, breathe, palette='vang')
    gradient_fade_out('' + text(LINES[8]), 0.25, palette='vang')

    # Đừng xa dù chỉ một phút   [letters: bạn chọn]
    sync_words(song, LINES[9], min(ENDS[9], LINES[10][0][1] - 0.3), mode='letters', palette='vang', indent=4)
    hold(song, text(LINES[9]), LINES[10][0][1] - 0.3, breathe, palette='vang', indent=4)
    dissolve_out('    ' + text(LINES[9]), 0.25, palette='vang')

    # Nếu trên đời có phép màu   [sparkle: bạn chọn]
    sync_words(song, LINES[10], ENDS[10], mode='sparkle', palette='ngoc', indent=4)
    hold(song, text(LINES[10]), LINES[11][0][1] - 0.1, shine, palette='ngoc', indent=4)
    newline()

    # Chính xác là chúng ta thuộc về nhau   [converge: bạn chọn]
    sync_words(song, LINES[11], ENDS[11], mode='converge', palette='ngoc')
    hold(song, text(LINES[11]), LINES[12][0][1] - 0.1, breathe, palette='ngoc')
    newline()

    # Hai hai hai hai hai hai hai   [bounce: bạn chọn]
    sync_words(song, LINES[12], min(ENDS[12], LINES[13][0][1] - 0.3), mode='bounce', palette='hong')
    hold(song, text(LINES[12]), LINES[13][0][1] - 0.3, breathe, palette='hong')
    center_out('' + text(LINES[12]), 0.25, palette='hong')

    # Hai ta rất xứng đôi   [hearts: bạn chọn]
    sync_words(song, LINES[13], ENDS[13], mode='hearts', palette='hong', indent=4)
    hold(song, text(LINES[13]), LINES[14][0][1] - 0.1, breathe, palette='hong', indent=4)
    newline()

    # Mãi mãi mãi mãi mãi mãi mãi   [jump: bạn chọn]
    sync_words(song, LINES[14], min(ENDS[14], LINES[15][0][1] - 0.3), mode='jump', palette='tim')
    hold(song, text(LINES[14]), LINES[15][0][1] - 0.3, breathe, palette='tim')
    sweep_out('' + text(LINES[14]), 0.25, palette='tim')

    # Mãi bên nhau suốt đời   [sparkle: bạn chọn]
    sync_words(song, LINES[15], ENDS[15], mode='sparkle', palette='tim', indent=4)
    hold(song, text(LINES[15]), LINES[16][0][1] - 0.1, breathe, palette='tim', indent=4)
    newline()

    # Sai sai sai sai sai sai sai   [glitch: bạn chọn]
    sync_words(song, LINES[16], min(ENDS[16], LINES[17][0][1] - 0.3), mode='glitch', palette='bien')
    hold(song, text(LINES[16]), LINES[17][0][1] - 0.3, breathe, palette='bien')
    drift_out('' + text(LINES[16]), 0.25, palette='bien')

    # Sai rồi cũng thành đúng   [scramble: bạn chọn]
    sync_words(song, LINES[17], ENDS[17], mode='scramble', palette='bien', indent=4)
    hold(song, text(LINES[17]), LINES[18][0][1] - 0.1, breathe, palette='bien', indent=4)
    newline()

    # Phải phải phải phải phải phải phải   [shake: bạn chọn]
    sync_words(song, LINES[18], min(ENDS[18], LINES[19][0][1] - 0.3), mode='shake', palette='hoanghon')
    hold(song, text(LINES[18]), LINES[19][0][1] - 0.3, breathe, palette='hoanghon')
    gradient_fade_out('' + text(LINES[18]), 0.25, palette='hoanghon')

    # Phải là của nhau thôi💕   [hearts: bạn chọn]
    sync_words(song, LINES[19], ENDS[19], mode='hearts', palette='hoanghon', indent=4)
    hold(song, text(LINES[19]), LINES[20][0][1] - 0.1, breathe, palette='hoanghon', indent=4)
    newline()

    # Hai hai hai hai hai hai hai   [bounce: bạn chọn]
    sync_words(song, LINES[20], min(ENDS[20], LINES[21][0][1] - 0.3), mode='bounce', palette='bac')
    hold(song, text(LINES[20]), LINES[21][0][1] - 0.3, breathe, palette='bac')
    dissolve_out('' + text(LINES[20]), 0.25, palette='bac')

    # Hai ta rất xứng đôi   [hearts: bạn chọn]
    sync_words(song, LINES[21], min(ENDS[21], LINES[22][0][1] - 0.3), mode='hearts', palette='bac', indent=4)
    hold(song, text(LINES[21]), LINES[22][0][1] - 0.3, breathe, palette='bac', indent=4)
    center_out('    ' + text(LINES[21]), 0.25, palette='bac')

    # Mãi mãi mãi mãi mãi mãi mãi   [jump: bạn chọn]
    sync_words(song, LINES[22], min(ENDS[22], LINES[23][0][1] - 0.3), mode='jump', palette='vang')
    hold(song, text(LINES[22]), LINES[23][0][1] - 0.3, breathe, palette='vang')
    sweep_out('' + text(LINES[22]), 0.25, palette='vang')

    # Mãi bên nhau suốt đời   [starfall: bạn chọn]
    sync_words(song, LINES[23], ENDS[23], mode='starfall', palette='vang', indent=4)
    hold(song, text(LINES[23]), ENDS[23] + 1.5, heartbeat, palette='vang', indent=4)
    newline()

    print('\n')
    song.wait_end()
except KeyboardInterrupt:
    pass
finally:
    show_cursor()
    print(RESET)
