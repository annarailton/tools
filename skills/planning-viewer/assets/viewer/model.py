"""Fictional example. Replace the site, source, dimensions and view for each job."""
from pathlib import Path
import sys

from geometry import Model


def generate(path):
    m = Model()
    brick, slate, glass, frame = 'bb8268', '595c64', '486880', 'f0e7d5'
    grass, path_colour, timber = 'a4b47e', 'cabda8', 'b39876'
    materials = {brick: 1, slate: 3, timber: 4, grass: 5, glass: 6, path_colour: 7}
    labels = []

    def glazing(wall, left, right, sill, head, panes):
        wall.rect(left, right, sill, head, frame, .025, True, True)
        width = (right-left)/panes
        for i in range(panes):
            x = left + i*width
            wall.rect(x+.055, x+width-.055, sill+.08, head-.08, glass, .045, False, True)

    # South is the garden side. Keep the camera target and context shared.
    m.flat(-28, -25, 34, 30, -.06, grass)
    m.flat(-.6, -5, 7, 0, -.025, path_colour)
    for left, number in [(-10, '8'), (12, '12')]:
        m.box(left, 1, left+6, 9, 0, 5.5, 'e6e6df')
        labels.append([number, [left+3, 5, 5.525], [1, 0, 0], 1.2])
    for x in (-2, 10):
        m.box(x, -12, x+.08, 5, 0, 1.6, timber)
    m.box(0, 0, 8, 7, 0, 5.6, brick)
    for x in (0, 8):
        m.face([(x, 0, 5.6), (x, 7, 5.6), (x, 3.5, 8)], brick)
    for y in (0, 7):
        m.face([(-.12, y, 5.6), (8.12, y, 5.6), (8.12, 3.5, 8), (-.12, 3.5, 8)], slate)
    south = m.wall('S', 0)
    for x in (1, 3.35, 5.7):
        south.rect(x, x+1.3, 3.55, 4.98, frame)
        for offset in (.08, .68):
            south.rect(x+offset, x+offset+.54, 3.63, 4.9, glass, .03)

    m.layer = 'existing'
    glazing(south, .8, 2.8, .8, 2.2, 2)
    glazing(south, 4.3, 5.4, 0, 2.2, 1)

    m.layer = 'proposed'
    m.box(0, -3.4, 6.5, 0, 0, 2.7, brick, hot=True)
    m.box(-.1, -3.5, 6.6, 0, 2.7, 2.87, slate, hot=True)
    glazing(m.wall('S', -3.4), .45, 6.05, 0, 2.35, 5)

    info = dict(title='Example house · Rear extension', subject='house',
                description='Garden view of a two-storey house with a proposed single-storey extension.',
                url='', credit='Fictional example for testing the viewer.')
    target = [4, 0, 3.2]
    m.export(path, info, id='example-house', materials=materials, labels=labels,
             camera=dict(pivot=target, radius=15, angle=-1.18, elevation=.39,
                         overview=target, pullback=1, obstacles=[]))


if __name__ == '__main__':
    generate(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('comparison.html'))
