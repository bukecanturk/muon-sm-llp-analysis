import pylhe
import math
import matplotlib.pyplot as plt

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
print(f"First 10 pT values in GeV: {[round(x,2) for x in muon_pT[:10]]}")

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
