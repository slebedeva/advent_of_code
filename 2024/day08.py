import numpy as np

# read input
with open("input08", "r") as f:
    inp = f.read().splitlines()
    
# make array
np_inp = np.array([[n for n in row] for row in inp])


# list of all chars as our dictionary keys
keys = np.unique(np_inp).tolist()

# store coordinates of all antennas in a dict per type
antennas = {k: [] for k in keys}
# store coordinates of all antinodes in a set (we count unique locations)
antinodes = set()
# go over the input row by row
for row in range(np_inp.shape[0]):
    for col in range(np_inp.shape[1]):
        char = np_inp[row][col]
        if char != ".":
            antennas[char].append((row,col))
            # calculate the coordinates of the two antinodes
            # pairing the new antenna with each of the previous ones
            # new antenna is guaranteed to be lower or equal because we go row by row
            # antinodes will be [i2-i1] above first (subtract coord) and below second (add coord);
            # [j2-j1] left of first (subtract) and right of second (add)
            if len(antennas[char])>1:
                for a in antennas[char][:-1]:
                    antinodes.add((a[0]-(row-a[0]), a[1]-(col-a[1]))) #first antinode (above and left)
                    antinodes.add(((row+(row-a[0]), col+(col-a[1])))) #second antinode / below and right

# return only those which are within matrix boundaries
antinodes = {(i,j) for i,j in antinodes if 0<=i<np_inp.shape[0] and 0<=j<np_inp.shape[1]}

if __name__=="__main__":
    print(len(antinodes))
