/* Step 2 helper. Hand the referees out again at random among the games of the same week, and measure every referee-team pairing each time.
   No referee is given the same team twice in a season more often than really happened, because the NFL avoids that.
   gcc -O3 -march=native -o reshuffle reshuffle.c -lm ;  ./reshuffle in.bin out.bin

   in   8 ints: games G, referees R, seasons S, measures M, draws B, swaps per game, fewest games in a pairing, and Q
        Only the first Q referees are measured, though all R are dealt again
        5 int arrays of length G: week, season, home team, away team, referee
        M x 2 x G doubles: how far the home team, then the away team, was from its own season average, in standard deviations
   out  for the real schedule and then each draw, for each measure: pairings, pairings past the 1-in-100 line, past 1-in-20,
        sum of squares, widest pairing, then for each measured referee the sum of squares over his teams and the number of teams */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s[2] = {88172645463325252ULL, 362436069362436069ULL};
static inline uint64_t next(void) { uint64_t a = s[0], b = s[1]; s[0] = b; a ^= a << 23; s[1] = a ^ b ^ (a >> 17) ^ (b >> 26); return s[1] + b; }
static inline uint32_t below(uint32_t n) { return (uint32_t)(((next() >> 32) * (uint64_t)n) >> 32); }
static int G, R, S, M, B, THIN, MIN, Q, *week, *season, *home, *away, *ref, *met; static long repeats;
static inline int *seen(int r, int g, int t) { return &met[((long)r * S + season[g]) * 32 + t]; }
static inline void leave(int r, int g) { repeats -= --*seen(r, g, home[g]); repeats -= --*seen(r, g, away[g]); }
static inline void join(int r, int g) { repeats += (*seen(r, g, home[g]))++; repeats += (*seen(r, g, away[g]))++; }
static void get(void *p, size_t size, size_t n, FILE *f) { if (fread(p, size, n, f) != n) { fprintf(stderr, "short input\n"); exit(1); } }
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "rb"); int head[8]; get(head, 4, 8, f); G = head[0]; R = head[1]; S = head[2]; M = head[3]; B = head[4]; THIN = head[5]; MIN = head[6]; Q = head[7];
  if (G < 1 || R < 1 || Q < 1 || Q > R) return 1;
  int **col[5] = {&week, &season, &home, &away, &ref}; for (int i = 0; i < 5; i++) { *col[i] = malloc(4L * G); get(*col[i], 4, G, f); }
  double *e = malloc(8L * M * 2 * G); get(e, 8, 2L * M * G, f); fclose(f);
  int W = 0; for (int i = 0; i < G; i++) if (week[i] >= W) W = week[i] + 1;
  int *start = calloc((size_t)W + 1, 4), *order = malloc((size_t)G * 4), *fill = calloc((size_t)W + 1, 4);
  for (int i = 0; i < G; i++) start[week[i] + 1]++;
  for (int i = 0; i < W; i++) start[i + 1] += start[i];
  for (int i = 0; i < G; i++) order[start[week[i]] + fill[week[i]]++] = i;
  met = calloc((long)R * S * 32, 4); for (int i = 0; i < G; i++) join(ref[i], i);
  long limit = repeats; double *sum = malloc(8L * M * R * 32); int *n = malloc(4L * R * 32); FILE *o = fopen(argv[2], "wb");
  for (int b = 0; b <= B; b++) {
    if (b) for (long k = 0; k < (long)THIN * G; k++) {
      int g = below(G), w = week[g], m = start[w + 1] - start[w]; if (m < 2) continue;
      int h = order[start[w] + below(m)]; if (h == g || ref[g] == ref[h]) continue;
      int x = ref[g], y = ref[h]; leave(x, g); leave(y, h); join(y, g); join(x, h);
      if (repeats > limit) { leave(y, g); leave(x, h); join(x, g); join(y, h); } else { ref[g] = y; ref[h] = x; }
    }
    memset(n, 0, 4L * R * 32); memset(sum, 0, 8L * M * R * 32);
    for (int i = 0; i < G; i++) { int a = ref[i] * 32 + home[i], c = ref[i] * 32 + away[i]; n[a]++; n[c]++; for (int m = 0; m < M; m++) { sum[(long)m * R * 32 + a] += e[2L * m * G + i]; sum[(long)m * R * 32 + c] += e[(2L * m + 1) * G + i]; } }
    for (int m = 0; m < M; m++) {
      float out[5] = {0}, *mine = calloc(2L * Q, 4);
      for (int i = 0; i < Q * 32; i++) if (n[i] >= MIN) { double z = sum[(long)m * R * 32 + i] / sqrt(n[i]); out[0]++; out[1] += fabs(z) > 2.5758; out[2] += fabs(z) > 1.95996; out[3] += z * z; if (fabs(z) > out[4]) out[4] = fabs(z); mine[2 * (i / 32)] += z * z; mine[2 * (i / 32) + 1]++; }
      fwrite(out, 4, 5, o); fwrite(mine, 4, 2L * Q, o); free(mine);
    }
  }
  fclose(o); return 0;
}
