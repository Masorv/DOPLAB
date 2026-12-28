#include <cmath>
#include <iomanip>
#include <iostream>

using namespace std;

int main() {
  double U, R, L, f, psi, t;
  if (!(cin >> U >> R >> L >> f >> psi >> t) || R <= 0 || L <= 0) {
    return 1;
  }

  const double pi = acos(-1.0);
  psi = psi * pi / 180.0;
  double omega = 2 * pi * f;
  double phi = atan(omega * L / R);
  double X = sin(phi) * sin(omega * t + psi - phi + pi / 2);
  double Y = cos(phi) * sin(psi - phi) * exp(-t * R / L);
  double UL = U * (X - Y);

  cout << fixed << setprecision(6) << UL << '\n';
  return 0;
}
