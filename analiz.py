import pylhe
import math
import matplotlib.pyplot as plt

#file: generate p p > mu- mu+ j & launch 10.000 events
file = "/mnt/c/Users/bukec/pp_mumuj/Events/run_01/unweighted_events.lhe"

muon_pT = []
muon_eta = []

for event in pylhe.read_lhe_with_attributes(file):
	for particle in event.particles:
		if particle.id in [13, -13]:
			px = particle.px
			py = particle.py
			pz = particle.pz
			p = (px**2 + py**2 + pz**2)**0.5

			pT = (px**2 + py**2)**0.5
			eta = 0.5 * math.log((p+pz)/(p-pz))

			muon_pT.append(pT)
			muon_eta.append(eta)

print(f"The total number of muons: {len(muon_pT)}")
print(f"Mean pT in :{sum(muon_pT)/len(muon_pT):.2f} GeV")
print(f"First 5 pT values in GeV: {[round(x,2) for x in muon_pT[:5]]}")

plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.xlabel("pT (GeV)")
plt.ylabel("Number of events")
plt.hist(muon_pT, bins =50)

plt.subplot(1,2,2)
plt.xlabel("Pseudorapidity (η)")
plt.ylabel("Number of events")
plt.hist(muon_eta, bins = 50)
plt.savefig("muon.png")
plt.show()

#mu1 stands for mu+ and mu2 stands for mu-

invariant_mass = []

for event in pylhe.read_lhe_with_attributes(file):
	mu_1 = None
	mu_2 = None
	
	for particle in event.particles:
		if particle.id == -13:
			mu_1 = particle
		elif particle.id == 13:
			mu_2 = particle

	if mu_1 is not None and mu_2 is not None:
		E_1 = mu_1.e
		E_2 = mu_2.e
		E_tot = E_1 + E_2
		px_tot = mu_1.px + mu_2.px
		py_tot = mu_1.py + mu_2.py
		pz_tot = mu_1.pz + mu_2.pz
		mass = (E_tot**2 - px_tot**2 - py_tot**2 - pz_tot**2)**0.5
		invariant_mass.append(mass)

print(f"Number of mu+ mu- pairs: {len(invariant_mass)}")

plt.hist(invariant_mass, bins = 100)
plt.xlabel("Invariant mass (GeV)")
plt.ylabel("Number of events")
plt.axvline(x=91.2, color='red', linestyle='--', label='Z boson mass (91.2 GeV)')
plt.savefig("invm.png")
plt.legend()
plt.show()
