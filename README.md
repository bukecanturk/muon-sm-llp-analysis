# Muon SM Analysis
This study simulates muon pair production (pp → μ+ μ- j) in SM using MadGraph5_aMC@NLO and presents the distribution results in histograms. Currently, the study has two main goals:
  1) Providing an SM background for LLP searches. Kinematic analysis of muon pT and pseudorapidity distributions are examined. 
  2) Determining the Z boson mass from the invariant mass of the muon pair.

### Simulation
Generated 10.000 events of *pp → μ⁺ μ⁻ j* using MadGraph5.

(In the production, intermediate particle is either a Z boson or virtual photon.)

### Analysis, Highlights & Results
  *Each event produces exactly one muon pair.*
  
  For kinematic analysis, both μ⁺ and μ⁻ are counted separately; therefore, for 10.000 events simulated, 20.000 muons are recorded.
  
  In contrary, for invariant mass reconstruction, μ⁺ and μ⁻ has to be identified separately.
  
  (To calculate the invariant mass, the relativistic formula
  $$
  m^2 = E^2 - p_x^2 + p_y^2 - p_z^2
  $$
  is used.)

![Kinematic plots](muon.png)
  The muon pT (transverse momentum) distribution peaks at 40-50 GeV. Since the initial state has no net pT in pp collisions and the momentum is conserved, the sum of pT in the final state must also be zero. This indicates that some other particles (accompanying jets) carry the balancing pT, which is reasonable. The point of peak (40-50 GeV) is less than Z boson's actual mass since the pT observed depends on the decay angle. 
  
  The muon pseudorapidity (η = −ln(tan θ/2), where θ is the polar angle measured from the beam axis) distribution is symmetric around η = 0, in the range of approximately -2.5 and 2.5 (corresponding to the ATLAS inner detector acceptance). The explanation for that is, each parton carries a different momentum, therefore the collision will have different scatterings in each event, causing the wide distribution.


![Invariant mass](invm.png)
  
  The invariant mass histogram shows a peak at around 90-95 GeV. Since the PDG value for Z boson mass is 91.1876 ± 0.0021 GeV, it is confirmed that the primary mediator in the process is Z boson.
  
  The rise at ~30 GeV points to off-shell Z and virtual photon contributions.
  
  *This simulation points out both the on-shell and off-shell regimes.*
  
### How to Reproduce
  1) Install MadGraph5_aMC@NLO and Python with pylhe and matplotlib.
  2) Apply the following steps:

       mg5_aMC> generate p p > mu+ mu- j

       output pp_mumuj

       launch
     
       (as mentioned, 10.000 events are simulated in this study, you may specify the number of events as desired. Higher number of events result in more applicable data.)
  4) The LHE file generated will be the path you will point as 'file' in 'analiz.py'.
  5) Run 'analiz.py' in Python.

### References
[1] J. Alwall et al., "The automated computation of tree-level and next-to-leading order differential cross sections, and their matching to parton shower simulations," JHEP 07 (2014) 079, arXiv:1405.0301 [hep-ph]

[2] F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026) Z boson mass listing:(https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf)

[3] ATLAS Collaboration, The ATLAS experiment at the CERN large hadron collider: a description of the detector configuration for Run 3, JINST 19 (2024) P05063. arXiv:2305.16623 [physics.ins-det], https://doi.org/10.1088/1748-0221/19/05/P05063

[4] ATLAS Collaboration, "Search for massive, long-lived particles in events with displaced vertices and displaced muons in pp collisions at √s = 13.6 TeV with the ATLAS experiment," Phys. Lett. B 878 (2026) 140509
