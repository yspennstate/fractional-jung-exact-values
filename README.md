# Exact values in a fractional Jung problem

Zenodo: [doi:10.5281/zenodo.24614847](https://doi.org/10.5281/zenodo.24614847) (all versions).

Yitzchak Shmalo, Einstein Institute of Mathematics, The Hebrew University of Jerusalem.

For a planar set of n points of diameter at most 1, let N_n(r) be the largest k such that every such set has k of its
points in some closed disk of radius r. Bezdek and Henderschedt determined N_n(1/4) for n not divisible by 7 and showed
N_{7k}(1/4) is k or k+1. This note proves N_{7k}(1/4) = k for every k >= 2, so that N_n(1/4) = ceil(n/7) for all n other
than 7, while N_7(1/4) = 2 by a theorem of Bateman and Erdos. It also proves N_n(sqrt(2)/4) = floor(n/4) + 1 for every n,
which settles the case 4 | n left open by Bezdek and Henderschedt, and N_n(r) = ceil(2n/3) for 2/sqrt(13) <= r < 1/sqrt(3),
where the previous lower bound was n/2.

- `paper/main.tex`, [`paper/main.pdf`](paper/main.pdf) ([Zenodo version](https://doi.org/10.5281/zenodo.24614848)): the paper (amsart, compiled with pdflatex).
- `code/check_quarter.py`: builds the 7k-point set of the first theorem for k = 2 and k = 3 in 60-digit arithmetic and
  checks that its diameter is 1 and that every (k+1)-point subset has smallest enclosing radius larger than 1/4; for the
  unperturbed set it finds a (k+1)-point subset of radius 1/4. Needs mpmath: `python code/check_quarter.py` (run with Python 3.14 and mpmath 1.3); it prints ALL PASS and exits 0, or FAIL and exits 1.
- `code/check_quarter_out.txt`: the output of that script.
- `SHA256SUMS`: checksums of the files above.
