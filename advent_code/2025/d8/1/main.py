"""

For this problem, I will separate it into two sub-tasks:

    Task 1:

        Given n vectors with 3 dimensions, I need to search the
        10 vector pairs with smallest distance.

        I will iterate over all vectors in O(n2) and rank the 
        euclidean distance of the vectors.

        hehe, I had to filter out the vectors that already had
        a comparison. Or just do the calculus for the 1st half TT

    Task 2:

        I need to clusterize the 10 shortest distances
"""

from dataclasses import dataclass
import argparse
from pathlib import Path
import math

@dataclass
class Vector:
    x: int
    y: int
    z: int

    def __hash__(self):
        return id(self)

@dataclass
class Score:
    distance: int
    v1: Vector
    v2: Vector

@dataclass
class Cluster:
    vectors: list[Vector]

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    # print(filename)
    vectors = []
    for line in filename.read_text().split():
        vector = list(map(int, line.split(',')))
        vector = Vector(*vector)
        vectors.append(vector)

    # print(vectors)
    n = len(vectors)
    scores = [[0 for _ in range(n)] for _ in range(n)]
    for idx, vector in enumerate(vectors):

        j = 0
        while j < n:
            distance = math.sqrt(pow(vectors[idx].x - vectors[j].x, 2) + pow(vectors[idx].y - vectors[j].y, 2) + pow(vectors[idx].z - vectors[j].z, 2))
            score = Score(distance, vectors[idx], vectors[j])
            scores[idx][j] = score
            j = j + 1

    # print(f"len(N): {len(scores)}")
    # print(f"len(m): {len(scores[0])}")
    filtered_scores = []

    # I can do the calculus here, there is no need to filter XD
    n = len(scores[0])
    for y in range(len(scores)):
        x = y + 1
        while x < n:
            if x != y:
                filtered_scores.append(scores[y][x])
            x = x + 1

    filtered_scores = sorted(filtered_scores, key=lambda x: x.distance)
    # print(len(filtered_scores))
    # print(len(scores)*len(scores[0]))
    # print("-----------------------")
    # print(filtered_scores[:1000])
    filtered_scores = filtered_scores[:1000]
    clusters = [Cluster([score.v1, score.v2]) for score in filtered_scores]
    # print(clusters)

    merged = 1
    while merged:
        merged = 0
        i = 0
        n = len(clusters)
        while i < n:

            j = i + 1
            while j < n:

                m = len(clusters[j].vectors)
                k = 0
                while k < m:
                    if clusters[j].vectors[k] in clusters[i].vectors:
                        for vector in clusters[j].vectors:
                            if vector not in clusters[i].vectors:
                                clusters[i].vectors.append(vector)
                        clusters.pop(j)
                        n = n - 1
                        # print('merged!')
                        merged = 1
                        break
                    k = k + 1
                j = j + 1
            i = i + 1

    print('------------')
    # print(clusters)
    total = list()
    for cluster in clusters:
        n = len(cluster.vectors)
        total.append(n)
        # print(f"cluster size: {n}")

    print(total)
    total = sorted(total, reverse=True)
    print(total)
    total = total[:3]
    print(total)

    res = 1
    for elem in total:
        res = elem * res
    print(res)


if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
