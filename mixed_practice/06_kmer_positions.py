# Assignment
# A k-mer is a substring of length k of a DNA sequence. Given a DNA string and a
# value of k, find all its k-mers, including the overlapping ones. Build two
# dictionaries: the first maps each k-mer to the number of times it occurs, the
# second maps it to the list of positions where it starts. Display both results
# for the sequence GTAGAGTAGT and k = 3.
#
# Solution

DNA = 'GTAGAGTAGT'
K = 3


def find_kmers(dna: str, k: int) -> tuple[dict[str, int], dict[str, list[int]]]:
    """Return the count and the starting positions of each k-mer."""
    counts: dict[str, int] = {}
    positions: dict[str, list[int]] = {}

    # The last k-mer starts k characters before the end; + 1 includes it, since
    # range excludes its upper limit.
    for i in range(len(dna) - k + 1):
        kmer = dna[i:i + k]

        counts.setdefault(kmer, 0)
        counts[kmer] += 1

        positions.setdefault(kmer, [])
        positions[kmer].append(i)

    return counts, positions


def main() -> None:
    """Display the k-mers of the sample sequence."""
    counts, positions = find_kmers(DNA, K)

    print(f"{K}-mers of {DNA}:")
    for kmer in counts:
        print(f"{kmer}: count {counts[kmer]}, positions {positions[kmer]}")


if __name__ == "__main__":
    main()
