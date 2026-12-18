Frequency-domain probe beam deflection
method for measurement of thermal
conductivity of materials on micron length
scale
Cite as: Rev. Sci. Instrum. 94, 014903 (2023); https://doi.org/10.1063/5.0126717
Submitted: 16 September 2022 • Accepted: 15 December 2022 • Published Online: 10 January 2023
Jinchi Sun, Guangxin Lv and David G. Cahill
ARTICLES YOU MAY BE INTERESTED IN
A VME: Versa Module Europa, crate controller for high speed data acquisition of
heterogeneous, multi-detector systems
Review of Scientific Instruments 94, 013304 (2023); https://doi.org/10.1063/5.0107168
Imaging suprathermal x-rays from a laboratory plasma jet using PIN-diode-based and
scintillator-based 1D pinhole/coded aperture cameras
Review of Scientific Instruments 94, 013504 (2023); https://doi.org/10.1063/5.0122760
An ultra-high vacuum system for fabricating clean two-dimensional material devices
Review of Scientific Instruments 94, 013903 (2023); https://doi.org/10.1063/5.0110875
Rev. Sci. Instrum. 94, 014903 (2023); https://doi.org/10.1063/5.0126717 94, 014903
© 2023 Author(s).

Review of
ARTICLE scitation.org/journal/rsi
Scientific Instruments
Frequency-domain probe beam deflection
method for measurement of thermal conductivity
of materials on micron length scale
Citeas:Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717
Submitted:16September2022•Accepted:15December2022•
PublishedOnline:10January2023
JinchiSun, GuangxinLv, andDavidG.Cahilla)
AFFILIATIONS
DepartmentofMaterialsScienceandEngineeringandMaterialsResearchLaboratory,UniversityofIllinois,Urbana,
Illinois61801,USA
a)Authortowhomcorrespondenceshouldbeaddressed:d-cahill@illinois.edu
ABSTRACT
Time-domainthermoreflectanceandfrequency-domainthermoreflectance(FDTR)havebeenwidelyusedfornon-contactmeasurementof
anisotropicthermalconductivityofmaterialswithhighspatialresolution.However,therequirementofahighthermoreflectancecoefficient
restrictsthechoiceofmetalcoatingandlaserwavelength.Theaccuracyofthemeasurementisoftenlimitedbythehighsensitivitytotheradii
ofthelaserbeams.Wedescribeanalternativefrequency-domainpump-probetechniquebasedonprobebeamdeflection.Thebeamdeflection
isprimarilycausedbythermoelasticdeformationofthesamplesurface,withamagnitudedeterminedbythethermalexpansioncoefficientof
thebulkmaterialtomeasure.Wederiveananalyticalsolutiontothecoupledelasticityandheatdiffusionequationsforperiodicheatingof
amultilayersamplewithanisotropicelasticconstants,thermalconductivity,andthermalexpansioncoefficients.Inmostcases,asimplified
modelcanreliablydescribethefrequencydependenceofthebeamdeflectionsignalwithoutknowledgeoftheelasticconstantsandthermal
expansioncoefficientsofthematerial.Themagnitudeoftheprobebeamdeflectionsignalislargerthanthemaximummagnitudeachievable
bythermoreflectancedetectionofsurfacetemperaturesifthethermalexpansioncoefficientisgreaterthan5×10−6 K−1.Theuncertainty
propagatedfromlaserbeamradiiissmallerthanthatinFDTRwhenusingalargebeamoffset.Wefindanearlyperfectmatchingofthe
measuredsignalandmodelprediction,andmeasurethermalconductivitieswithin6%ofacceptedvaluesformaterialsspanningtherangeof
polymerstogold,0.1–300W/(mK).
PublishedunderanexclusivelicensebyAIPPublishing.https://doi.org/10.1063/5.0126717
I.INTRODUCTION accurate measurements of in-plane thermal conductivity or high
spatial resolution measurements of materials with low thermal
Pump-probe optical techniques based on time-domain ther- conductivity, a metal with low thermal conductivity is needed to
moreflectance(TDTR)1–4andfrequency-domainthermoreflectance suppresslateralheatspreadinginthemetalcoating.21,22
(FDTR)5 have been developed for non-contact measurement of TheaccuracyofTDTRandFDTRisoftenlimitedbythesys-
thermal conductivity of thin film and bulk materials. TDTR tematic error propagated from the uncertainties in the pump and
and FDTR are widely used for the measurement of anisotropic probe beam radii.23 This problem is compounded when working
thermal conductivity6–12 and thermal conductivity mapping with at high spatial resolution because of the small depth of focus and
micrometer-scalespatialresolution.13–19Inthesetechniques,ametal
thedifficultyinaccuratelydeterminingtheintensityprofileonsmall
coatingservesasthethermometerbygeneratingathermoreflectance lengthscales.Inathermalconductivitymappingexperiment,adrift
signal;i.e.,thesignalderivesfromthechangeofreflectivityRwith in the position of the sample surface relative to the focal point
temperature T. Combinations of the metal and laser wavelength of the laser beams propagates into systematic errors in thermal
thatgivelargethermoreflectancecoefficient 1dR andthusthelarge conductivityasafunctionofposition.
RdT
magnitudeofthesignalaretypicallyusedtomaximizethesignal- InaTDTRorFDTRmeasurementscheme,thedeflection(i.e.,
to-noise ratio; common examples are Au at a laser wavelength of a small change in direction) of the probe beam that is offset with
532 nm and Al at a laser wavelength of 785 nm.20 However, for respecttothepumpbeamisanalternativesignalfordetectingthe
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-1
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |             |     |     |     |     |     | ARTICLE |     | scitation.org/journal/rsi |     |     |     |
| ---------- | ----------- | --- | --- | --- | --- | --- | ------- | --- | ------------------------- | --- | --- | --- |
| Scientific | Instruments |     |     |     |     |     |         |     |                           |     |     |     |
changeoftemperature.Thebeamdeflectioniscreatedbythermoe- symmetry.Thecalculationcanthusbegreatlyacceleratedbyselect-
lasticdeformationofthesamplesurface.Utilizingtheprobebeam ing a cylindrical coordinate system and making use of Hankel
deflectionsignal,Opsaletal.developedatechniqueformeasuring transforms.AsshowninFig.1(a),wechooser=0atthecenterof
thethicknessofbothtransparentandopaquethinfilmswithhigh thepumpbeam,z=0atthesurfaceofthebulkmaterial,andzˆpoint-
spatialresolution.24
ingtowardtheinteriorofthesample.ViaHelmholtz’stheorem,the
We have previously used a frequency-domain probe beam displacementfieldu=u r rˆ+u z zˆcanbewrittenas
deflection(FD-PBD)methodtomeasurethethermaldiffusivityof
transparentpolymersattachedtoanAl-coatedsilicasubstrate.With u=∇φ+∇×ψ, (1a)
| the laser beams | passing through | the | polymer,25,26 | the probe beam |     |     |     |     |     |     |     |     |
| --------------- | --------------- | --- | ------------- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
deflection signal is generated by the temperature dependence of where φ is a scalar dilatational potential, ψ=ψr rˆ+ψ θˆ +ψz zˆ a
θ
the index of refraction n. This approach is limited to transparent vectorpotential,giving
materialsandmaterialswithsmallelasticconstantssothatthether-
moelastic stresses in the material do not significantly deform the ∂φ ∂2ψ ∂φ 1 ∂ ∂ψ
| silicasubstrate. |                    |       |        |                 |     | u r= | +   | ,    | u z= | − (r | ),  | (1b) |
| ---------------- | ------------------ | ----- | ------ | --------------- | --- | ---- | --- | ---- | ---- | ---- | --- | ---- |
|                  |                    |       |        |                 |     |      | ∂r  | ∂z∂r | ∂z   | r ∂r | ∂r  |      |
| In this          | paper, we describe | a new | FD-PBD | method for mea- |     |      |     |      |      |      |     |      |
∂
surementofthermalconductivityofbulkmaterials,whichremoves where ψ is defined by ψ θ=− 1 ψ . The governing equations of
r ∂ r
theselimitations.Basically,theprobebeamdeflectionsignalisgen- elasticityaregivenby29
eratedbythethermoelasticdeformationofthebulkmaterialtobe
measured.Metallicmaterialscanbemeasureddirectly;othermate- 2φ−φ¨/v 2 =γT, v 2 =(λ+2μ)/ρ, (2a)
|     |     |     |     |     |     |     | ∇   | L   | L   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
rialsarefirstcoatedwithametalfilm.Thesignalismeasuredasa
functionofthemodulationfrequencyofthepumpbeam,andthe
dataarefittedtoamodeltoextractthethermalconductivityofthe 2ψ−ψ¨/v 2 2
|           |              |               |     |                          |       |                      | ∇   |     | =0, v | =μ/ρ,      |             | (2b) |
| --------- | ------------ | ------------- | --- | ------------------------ | ----- | -------------------- | --- | --- | ----- | ---------- | ----------- | ---- |
| material. |              |               |     |                          |       |                      |     | T   | T     |            |             |      |
| The rest  | of the paper | is structured | as  | follows: In Sec. II, the |       |                      |     |     |       |            |             |      |
|           |              |               |     |                          | where | γ=α T(3λ+2μ)/(λ+2μ), |     |     | λ and | μ the Lamé | parameters, |      |
model is derived in detail. In Sec. III, the experimental measure- and α the linear coefficient of thermal expansion. With the
T
ment of probe beam deflection is explained. In Sec. IV, analysis mechanical constraint by the metal coating neglected, Eq. (2) is
of the magnitude of the signal, discussion of simplification of the subjected to the stress-free condition at the interface between the
model,sensitivityanduncertaintyanalysis,andfittingresultsofthe metalcoatingandthebulkmaterial,
experimentaldataarepresented.Wehighlightseveralfeaturesofthis
methodascomparedwithFDTR,includingalargermagnitudeof σzr∣z=0=0, σzz∣z=0=0. (3)
| signal, flexible | choices of | the metal | coating | and laser wavelength, |     |     |     |     |     |     |     |     |
| ---------------- | ---------- | --------- | ------- | --------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
andsmalleruncertaintypropagatedfromthelaserbeamradii.We ViaHooke’slaw,thestrain-displacementrelation30andEq.(1),σzr
validatethisworkbydemonstratinganearlyperfectmatchingofthe
andσzz inEq.(3)canbeexpressedbyφandψ,giving
modelwiththemeasureddataandanoverallagreementofmeasured
thermalconductivitieswithin6%ofacceptedvaluesintherangeof ∂φ ∂2ψ 1 ∂ ∂ψ
|                |                |           |            |      |     |     | 2     | +    | − (r      | )=0, |     | (4a) |
| -------------- | -------------- | --------- | ---------- | ---- | --- | --- | ----- | ---- | --------- | ---- | --- | ---- |
| 0.1–300W/(mK). |                |           |            |      |     |     | ∂z    | ∂z2  | r ∂r      | ∂r   |     |      |
| I I. M O D E   | L OF P R O B E | B E A M D | E F L E CT | IO N |     |     |       |      |           |      |     |      |
|                |                |           |            |      |     |     | ∂ 2 φ | 2v 2 | /v 2 −1 ∂ | ∂ φ  |     |      |
|                |                |           |            |      |     |     |       | T    | L         |      |     |      |
A . Is ot ro p ic fre e t h e rm a l e xp a n s io n m od el − (r )
|     |     |     |     |     |     |     | ∂ z 2 |     | r ∂ r | ∂ r |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | ----- | --- | --- | --- |
Thissimplifiedmodelneglectsallmechanismsofprobebeam
d e fl e c tio n ex c e p t t h e d e fo rm at i on o f th e s u rf a ce o f t h e b u l k m a t e r i a l 2 2 ∂2ψ
|     |     |     |     |     |     |     | 2v  | /v ∂ |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
d u e t o fr ee t h e r m a l e x p an sio n , i.e ., w i th o u t m e c h a n ic a l c o ns t r a i n t − T L (r )−γT=0. (4b)
|     |     |     |     |     |     |     |     | r ∂r | ∂r∂z |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- |
bythemetalcoating.Thematerialisassumedtobealinearlyelastic
semi-infinite solid with isotropic elastic and thermal expansion AfterHankeltransform[g(r)tog(k)]andFouriertransform
| properties.TheheatingisduetotheabsorptionofaGaussianpump |     |     |     |     | [h(t)toh˜ |     |     |     |     |     |     |     |
| -------------------------------------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
(ω)],thegoverningequationsEq.(2)become
beambythemetalcoating.Thesolutionofprobebeamdeflection
forthissituationhasbeenreportedinourpreviousworkonprobe
|     |     |     |     |     |     |     | ∂ 2 ̃φ |     |     |     | 1/2 |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
beamdeflection,27,28whichisbasedonasolutionofsurfacedisplace- =α2̃φ+γT̃, α=(k2 −ω2 /v 2 , (5a)
|     |     |     |     |     |     |     | ∂ z 2 |     |     | L ) |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
mentderivedwiththenon-Fourierlawofheatconductionequation
| thatinvolvesarelaxationtime.29 |     | Here,weobtainthetemperature |     |     |     |     |     |     |     |     |     |     |
| ------------------------------ | --- | --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
fi e ld w i t h F o ur i er l aw o f h eat c o n d u c tio n e qu at io n i n st e a d , w h i l e 2 ψ̃
|     |     |     |     |     |     |     | ∂ =β2̃ψ, |     | β=(k2 −ω2 | 2 1/2 |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --------- | ----- | --- | --- |
th e de r i v at io n o f pr o be b ea m de fl e c t io n g ive n th e te m p e r a tu r e fi e l d /v ) , (5b)
|     |     |     |     |     |     |     | ∂ z 2 |     |     | T   |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
essentiallyfollowspreviouswork27–29andiselaboratedheretofillin
whiletheboundaryconditionsEq.(4)become
someintermediatestepsinthederivationthatarenotincludedin
theoriginalpaper.29
| Sinceheatingbythepumpbeamhascylindricalsymmetry,the |     |     |     |     |     |     | ∂̃φ     | ∂2̃ψ |                  |     |     |      |
| --------------------------------------------------- | --- | --- | --- | --- | --- | --- | ------- | ---- | ---------------- | --- | --- | ---- |
|                                                     |     |     |     |     |     |     | 2 ∣z=0+ |      | ∣z=0+k2ψ̃∣z=0=0, |     |     | (6a) |
temperature field T and displacement field u also have cylindrical ∂z ∂z2
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-2
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |             |     |     |     |     |     |     | ARTICLE |     | scitation.org/journal/rsi |     |     |
| ---------- | ----------- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------------------- | --- | --- |
| Scientific | Instruments |     |     |     |     |     |     |         |     |                           |     |     |
FIG.1.Illustrationoffrequency-domainprobebeamdeflection(FD-PBD)system:(a)Samplegeometry,(b)Optics.Thepumpbeam(inred)andprobebeam(inblue)
areCWlasersatwavelengthof660and640nm,respectively.Thepumpandprobebeamshaveanoffsetalongtheverticaldirection.Thepumpbeamismodulatedat
frequencyfwhiletheprobebeamistypicallyunmodulated.Aquadrant-cellphotoreceiverisusedwithalock-inamplifiertomeasuretheprobebeamdeflectionalongthe
verticaldirectionatfrequency f.If f isabovetheupperlimitofmeasurementofthequadrant-cellphotoreceiver,theprobebeamismodulatedatfrequency f+f to
dec
| measurethesignalatthedifferencefrequencyf |       |     |              | dec .    |      |           |           |            |       |                         |     |        |
| ----------------------------------------- | ----- | --- | ------------ | -------- | ---- | --------- | --------- | ---------- | ----- | ----------------------- | --- | ------ |
|                                           | ∂2̃φ  |     |              |          |      |           |           |            |       | e−ζz                    |     |        |
|                                           |       |     | k2 2         | 2        |      |           |           |            | e−αz  |                         |     |        |
|                                           |       | ∣ + | (2v /v       | −1)̃φ∣ , |      |           |           | ̃φ=γT bs(a |       | + ),z>0,                |     | (10)   |
|                                           | ∂z2   |     | T            | L        |      |           |           |            | φ     | ζ2−α2                   |     |        |
|                                           |       | z=0 |              | z=0      |      |           |           |            |       |                         |     |        |
|                                           |       |     | ψ̃           |          |      |           |           |            |       | e−βz,z>0,               |     |        |
|                                           | +2k2v | 2   | 2 ∂ ∣z=0−γT̃ |          |      |           |           | ψ̃=γT      | bs a  | ψ                       |     | (11)   |
|                                           |       | /v  |              | ∣z=0=0.  | (6b) |           |           |            |       |                         |     |        |
|                                           |       | T   | L ∂ z        |          |      |           |           |            |       |                         |     |        |
|                                           |       |     |              |          |      | where the | constants | a          | and a | are uniquely determined |     | by the |
|                                           |       |     |              |          |      |           |           | φ          | ψ     |                         |     |        |
ThetemperaturefieldT̃isgovernedbytheFourierlawofheat boundaryconditionsEq.(6)tobe
conductionafterHankelandFouriertransform,31
|     |      |     |      |         |     |     |     |       | ζ        | β2 +k2  |     |     |
| --- | ---- | --- | ---- | ------- | --- | --- | --- | ----- | -------- | ------- | --- | --- |
|     |      |     |      |         |     |     |     | a φ=− |          | + a ψ , |     |     |
|     | ∂2T̃ |     | Λrk2 | iωC 1/2 |     |     |     |       | α(ζ2−α2) | 2α      |     |     |
=ζ2T̃,
|     |     |     | ζ=( | + ) , | (7) |     |     |     |          |                |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | -------- | -------------- | --- | --- |
|     | ∂z2 |     | Λz  | Λz    |     |     |     |     |          |                |     |     |
|     |     |     |     |       |     |     |     | 2   | v 2 (α 2 | k 2 2v 2 v 2 1 |     |     |
|     |     |     |     |       |     |     |     |     | L +      | ( T / L − ) )  |     |     |
w h e re Λ z a n d Λ r a r e t he c ro s s-p l a n e a n d i n - p la n e th e r m a l c o n d u c - a ψ= .
|     |     |     |     |     |     |     |     | v 2( | ζ + α )( ( | β 2 + k 2 ) 2 − 4 k 2α | β)  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---------- | ---------------------- | --- | --- |
tiv i ty ,r es p e c tiv e ly , a n d C = ρ c t h e v o l u m e t r ic h e at c a p ac i ty , g i v in g T
p
thetemperaturefieldinthebulkmaterial,
|     |     |     |     |     |     | The | surface | displacement |     | of this “isotropic | free | thermal |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------------ | --- | ------------------ | ---- | ------- |
̃Z
T̃ e−ζz,z>0, e x p a n si o n ” m o d e l, ( k ,ω ) ≡ − ̃u z∣ (the minus sign makes
|     |     | =T  |     |     | (8) |                 |            | iso −    | fr e e          | z= 0          |     |     |
| --- | --- | --- | --- | --- | --- | --------------- | ---------- | -------- | --------------- | ------------- | --- | --- |
|     |     |     | bs  |     |     | d is p l ac e m | e n to u t | w ar d p | o s i t iv e )i | s gi ve n b y |     |     |
T̃
w h e r e t h e s u rf a ce t em p er at u r e T ≡ ∣ z =0 is s o lv e d by t r a ns f e r β2 k2
|     |     |     | b s |     |     |     |     | ̃Z  |     | −   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
m a tr i x a p pr o a c h fo r h ea t c o n du c t io n i n se mi - in fi n ite ai r / m e t a l iso−free(k,ω)= γT bs a ψ . (12)
2
coating/semi-infinitematerialsystemasdetailedintheliterature.2,31
Basically, Eq. (7) applies to each layer given the thermal conduc- The“lowfrequencyapproximation”isapplicableismostcases,
| tivity and | volumetric | heat capacity. |     | Adiabatic boundary | condition |     |     |     |     |     |     |     |
| ---------- | ---------- | -------------- | --- | ------------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
appliesatz→±∞,whileheatfluxboundaryconditionappliesatthe ω2 2 ≪k2, ω2 2 ≪k2.
|                                         |     |     |        |     |     |                                  |     | /v  |     | /v  |                | (13) |
| --------------------------------------- | --- | --- | ------ | --- | --- | -------------------------------- | --- | --- | --- | --- | -------------- | ---- |
| air/metalinterfacewiththeheatfluxequals |     |     |        |     |     |                                  |     |     | T   | L   |                |      |
|                                         |     |     |        |     |     | Toseethis,givenaradiiofpumpbeamw |     |     |     |     | ∼10μm,consider |      |
|                                         |     |     | 2k2/8, |     |     |                                  |     |     |     | 0   |                |      |
̃P=P e−w 0 (9) arelativelyextremecaseoffrequencyashighas f =ω/2π∼1MHz
0
|     |     |     |     |     |     | andspeedofsoundaslowasv |     |     |     | ,v ∼1000m/s,thenω2 | /v  | 2,ω2 /v 2 |
| --- | --- | --- | --- | --- | --- | ----------------------- | --- | --- | --- | ------------------ | --- | --------- |
|     |     |     |     |     |     |                         |     |     | T   | L                  |     | T L       |
where P is the amplitude of the fundamental harmonic of the ∼(2π/1000μm)2 ≪(2π/w )2 ∼k2.Notethatthefrequencyofinter-
| 0   |     |     |     |     |     |     |     |     | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the1/e2
absorbedpowerofmodulatedpumplaser,w 0 radiiofthe estistypicallysmallerthan1MHzbecausethefrequencyofinterest
pumpbeam. shiftstosmallervalueswithdecreasingthermaldiffusivity(asshown
WiththetemperaturefieldgivenbyEq.(8),thegeneralsolution later) and 1 MHz is for a high thermal diffusivity material such
| ofthegoverningequationsEq.(5)is |     |     |     |     |     | asgold. |     |     |     |     |     |     |
| ------------------------------- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-3
PublishedunderanexclusivelicensebyAIPPublishing

Review of
ARTICLE scitation.org/journal/rsi
Scientific Instruments
MakinguseofEq.(13),Eq.(12)reducesto constants and thermal expansion coefficients of the metal coat-
ingandthebulkmaterial.Furthermore,theisotropicfreethermal
̃Z iso−free(k,ω)= α T(3λ+
1
2
−
μ
v T 2
)/
/
(
v
λ
L 2
+2μ)
k
T̃
+
bs
ζ
=2(1+ν)α
Tk
T
+
bs
ζ
, e m x e p c a h n
T
a s
o
n io i
a
s n
d
m
d
o s
r
f
e
o t
s
t h
s
h e
t
e
h
r m
e
t
s
h o
e
a d
d
n e
r
l
a
s n u
w
e r
b
f g a
a
l c e
c
e c
k
t
s
d s
o
e p f
f
o r
t
o
h
rm b
e
e
i
a
s
t b
o
i e o
tr
a n
o
m .
pi
d
c
e
f
fl
re
e
e
ct
t
i
h
o
e
n
rm
cr
a
e
l
a
e
t
x
e
p
d
a
b
n
y
-
(14) sionmodel,wepresenthere“thefullmodel”ofprobebeamdeflec-
where the second equality is via the conversion formulas between
tion for metal-coated bulk material measured in air. The sample
elastic properties and ν is the Poisson’s ratio. In this low fre-
surfacedeformationiscalculatedforafinitethicknessmetalcoating
quency approximation, the frequency dependence of the surface
onasemi-infinitebulkmaterial,whereboththemetalcoatingand
deformation on elastic properties is eliminated, which is desirable
thebulkmaterialhavetheanisotropicthermalexpansion,thermal
for frequency-domain measurement of thermal conductivity, heat
conductivity,andelasticconstants;i.e.,thermalexpansionandther-
capacity,andcoefficientofthermalexpansion.
malconductivityaredescribedbysecondranktensorsandtheelastic
An inverse Hankel transform is then applied to obtain the
constantsaredescribedbyfourthranktensors.Wealsoincludethe
surfacedisplacementinrealspace,
probe beam deflection contributed by the changes of optical path
lengthinairandchangesinthephaseofthereflectioncoefficient
1 +∞
Z˜ iso−free(r,ω)=
2π∫
0
̃Z iso−free(k,ω)J 0(kr)kdk. (15) d
m
u
e
e
ta
t
l
o
c
t
o
h
a
e
ti
t
n
em
g.
peraturedependenceoftherefractiveindexofairand
TheCartesiancoordinatesystemissetupwithx=y=0atthe
Thesurfaceslopeisthus centerofthepumpbeam,z=0atthesurfaceofthebulkmaterial,
and zˆ pointing toward the interior of the sample. The governing
∂
∂
r
Z˜ iso−free(r,ω)=
2
1
π∫ 0
+∞ ̃Z iso−free(k,ω)(−J 1(kr))k2dk. (16)
+
eq
u
u
y
a
yˆ
ti
+
on
u
s
z zˆ
o
a
f
r
e
e
l
g
as
iv
ti
e
c
n
ity
by
a
30
s expressed by the displacement u=u x xˆ
byth I e f p t r h o e b s e u b r e fa a c m e , s t l h o e pe pr is ob n e ea b r e l a y m co d n e s fl t e a c n t t io in n t a h n e gl r e an w g o e u o ld f s r im co p v l e y re b d e ∂ ∂ σ x xx + ∂ ∂ σ y xy + ∂ ∂ σ z zx =ρu¨ x , (18a)
twicethesurfaceslope.Thisconditionisnotwellsatisfiedforatyp-
icalexperimentbecausetheradiioftheprobebeamarecomparable
t t o ha t t h t e h r e ad fo ii ll o o f w t i h n e g p c u o m nv p ol b u e t a io m n .N of e t v h e e rt p h r e o le b s e s, i w nt e en p s r i e t v y io w u i s th ly t s h h e ow su e r d - ∂ ∂ σ x xy + ∂ ∂ σ y yy + ∂ ∂ σ z zy =ρu¨ y , (18b)
face slope gives a good description of the probe beam deflection
angle,32
θ˜ iso−free(r 0 ,ω)= C p π robe ∫ 0 +∞ ̃Z iso−free(k,ω)e−w 0 2k2/8 (−J 1(kr 0))k2 ( d 1 k 7 , ) wherethestressesare ∂ ∂ w σ x z r x it + ten ∂ ∂ i σ n y zy te + rm ∂ ∂ s σ z z o z f = di ρ sp u¨ l z a , cementsby (18c)
where C is a material-independent constant on the order of
probe
u d u d o c t s i t s h y m i f i e n l p p a s e l f i t a t a l t o i t h a e i r c c l y r o l g n e a N o , m a n e l e c e p p w l o n e y a f c p o t fi f 0 t o o b e r t l w i c i r u m e o t e e i t u h q e g t n e h s p w r e e u n h a t a d e o e t i t o 1 r n s n u e f i / e o o n t s c e e o d t f u y 2 h i t u t t s r t h w h e o r h r f a a f a a e i e p m s t t h c d r h s p u i e e t i m u s e u i h m a t t m d h m t e n a h o i p e e l n f o o e f r p d o f e d g t a b t o h x a r d . e t i b c m p n e a n h i a u y a m d a fl l a p s n t t u t l u p , h e s i o t e o m r i i n h e f . o n o n e g e n p c c b p . s t , e u p . h e r a t a d o r r T h b n o n v o b h e e d f b a d b e a i t t y e l s u m h p i b t n e b r i e r t e s . m e e h o e a o a a v e b m o p b r m a e f e j s l s e i a r t b t u d c d e a h n e t p a e t e d i a i u d e fl v f m r r s e y e d t p e a h c - , c l m o s t e e e r i t n s c o 0 x a p p i o s t c t n l t r , e i m e u h o o w a r e n d p s s t s h u u u o i m o i p o r r n c c f f f r n o f t h a a e i s n d n c c o e i i e e s s - - t t f ⎡ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎣ σ σ σ σ σ σ x x z y z z x y z x y y ⎤ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎦ = ⎡ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎣ C C C C C C ′ ′ ′ ′ ′ ′ 1 1 1 1 1 1 4 5 6 1 2 3 C C C C C C ′ ′ ′ ′ ′ ′ 1 2 2 2 2 2 2 2 3 4 5 6 C C C C C C ′ ′ ′ ′ ′ ′ 2 3 3 4 3 1 3 3 4 5 6 3 C C C C C C ′ ′ ′ ′ ′ ′ 1 2 3 4 4 4 4 4 4 4 5 6 C C C C C C ′ ′ ′ ′ ′ ′ 1 2 4 4 5 5 5 5 5 5 5 6 C C C C C C ′ ′ ′ ′ ′ ′ 5 6 1 2 3 4 6 6 6 6 6 6 ⎤ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎦ ⎡ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢ ⎢∂ ∂ ∂ ∂ ∂ ∂ ∂ ∂ ∂ ∂ ∂ u u u u u u z z x y z x x y x y z + + − − − α α α ∂ ∂ ∂ ∂ ∂ y z x u u u y x T T T z y z ⎤ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ ⎥ , (19)
⎢ + ⎥
⎢ ∂y ∂x ⎥
⎣ ⎦
B.Thefullmodel
The deformation of the surface of the sample (metal coat- via the inverted Duhamel-Neumann law and strain-displacement
ing/bulk material) can be different from the prediction of the relation,30whereαx ,αy ,andαz arethelinearcoefficientofthermal
isotropicfreethermalexpansionmodelduetotwoissues.Thefirst expansionalong xˆ,yˆ,andzˆ,respectively(assumingalloff-diagonal
issue is the effects of the metal coating on the deformation of the componentsinthethermalexpansiontensorbeingzero),theelastic
samplesurface,includingthethermalexpansionofthemetalcoat- constantsC′ areacomponentoftheforth-ranktensorofstiffness
mn
ing, the elastic deformation of the bulk material created by the underthecurrentcoordinatesystem(thesinglenumberm,n=1–6
thermal expansion stress of the metal coating, and the constraint istheabbreviatedsubscriptsofthepairs11,22,33,23,31,and12).
ofthethermalexpansionstrainofthebulkmaterialbythestiffness Sinceelasticconstantsaretypicallyknownunderthecoordinatesys-
of the metal coating. The second issue is the anisotropy of elastic temofcrystalaxes,thetransformationofthetensorofstiffnessneeds
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-4
PublishedunderanexclusivelicensebyAIPPublishing

Review of
ARTICLE scitation.org/journal/rsi
Scientific Instruments
tobeperformedconsideringtheorientationofthecrystalaxeswith With the approximation of the heating by the laser entering
respecttothecurrentcoordinatesystem33. fromthesamplesurface,andassumingalloff-diagonalcomponents
The governing equations Eq. (18) are subjected to stress-free inthethermalconductivitytensorbeingzero,thetemperaturefield
conditionsatthesurfaceofthemetalcoatingandcontinuitycondi- Tisgovernedby
tionsattheinterfacebetweenthemetalcoatingandthebulkmaterial
asfollows:30 ∙ ∂2T ∂2T ∂2T
CT=Λx∂x2 +Λy∂y2 +Λz∂z2 , (21)
σzx∣z=−L=0, σzy∣z=−L=0, σzz∣z=−L=0, (20a)
AfterFouriertransforms[h(x,y,t)tohˆ (η,ξ,ω)],thegoverning
σzx∣z=0− =σzx∣z=0+, σzz∣z=0− =σzz∣z=0+, equationsEq.(18)andthird,fourth,andfifthrowsofEq.(19)are
(20b) rearrangedtothefollowingform,34
σzz∣z=0− =σzz∣z=0+,
dS
u x∣z=0− =u x∣z=0+, u y∣z=0− =u y∣z=0+, u z∣z=0− =u z∣z=0+, (20c) A dz =BS+DTˆ, S=[uˆ x uˆ y uˆ zσˆ zxσˆ zyσˆ zz] T, (22)
whereListhethicknessofthemetalcoating. wherethematricesaregivenby
⎡ ⎢ ⎢ iC′ 15 η+iC′ 56 ξ iC′ 14 η+iC′ 46 ξ iC′ 13 η+iC′ 36 ξ 1 0 0 ⎤ ⎥ ⎥
⎢ ⎥
⎢
⎢
iC′
56
η+iC′
25
ξ iC′
46
η+iC′
24
ξ iC′
36
η+iC′
23
ξ 0 1 0⎥
⎥
⎢ ⎥
⎢ ⎢ 0 0 0 0 0 1⎥ ⎥
A=⎢
⎢ ⎢ ⎢ C′ 55 C′ 45 C′ 35 0 0 0
⎥
⎥ ⎥ ⎥
, (23)
⎢ ⎥
⎢ C′ C′ C′ 0 0 0⎥
⎢ 45 44 34 ⎥
⎢ ⎥
⎢ ⎢ C′ 35 C′ 34 C′ 33 0 0 0 ⎥ ⎥
⎣ ⎦
⎡ ⎢ ⎢ −ρω2 +C′ 11 η2 +2C′ 16 ηξ+C′ 66 ξ2 C′ 16 η2 +(C′ 12+C′ 66)ηξ+C′ 26 ξ2 η2C′ 15+(C′ 14+C′ 56)ηξ+C′ 46 ξ2 0 0 0 ⎤ ⎥ ⎥
⎢ ⎥
⎢
⎢
C′
16
η2 +(C′ 12+C′ 66)ηξ+C′
26
ξ2 −ρω2 +C′
66
η2 +2C′
16
ηξ+C′
22
ξ2 C′
56
η2 +(C′ 46+C′ 25)ηξ+C′
24
ξ2 0 0 0⎥
⎥
⎢ ⎥
⎢ ⎢ 0 0 −ρω2 −iη −iξ 0⎥ ⎥
B=⎢
⎢ ⎢ ⎢ −iC′ 15 η−iC′ 56 ξ −iC′ 56 η−iC′ 25 ξ −iC′ 55η−iC′ 45 ξ 1 0 0
⎥
⎥ ⎥ ⎥
, (24)
⎢ ⎥
⎢
⎢
−iC′
14
η−iC′
46
ξ −iC′
46
η−iC′
24
ξ −iC′
45
η−iC′
44
ξ 0 1 0⎥
⎥
⎢ ⎥
⎢ ⎢ −iC′ 13 η−iC′ 36 ξ −iC′ 36 η−iC′ 23 ξ −iC′ 35 η−iC′ 34 ξ 0 0 1 ⎥ ⎥
⎣ ⎦
⎡ ⎢ ⎢ (iC′ 11 η+iC′ 16 ξ)αx+(iC′ 12 η+iC′ 26 ξ)αy+(iC′ 13 η+iC′ 36 ξ)αz ⎤ ⎥ ⎥
⎢ ⎥
⎢ ⎢(iC′
16
η+iC′
12
ξ)αx+(iC′
26
η+iC′
22
ξ)αy+(iC′
36
η+iC′
23
ξ)αz ⎥
⎥
⎢ ⎥
⎢ ⎢ 0 ⎥ ⎥
D=⎢
⎢ ⎢ ⎢ C′ 15 αx+C′ 25 αy+C′ 35 αz
⎥
⎥ ⎥ ⎥
, (25)
⎢ ⎥
⎢
⎢
C′
14
αx+C′
24
αy+C′
34
αz ⎥
⎥
⎢ ⎥
⎢ ⎢ C′ 13 αx+C′ 23 αy+C′ 33 αz ⎥ ⎥
⎣ ⎦
TheboundaryconditionsEq.(20)afterFouriertransformsare The governing equation of temperature field Eq. (21) after
givenby Fouriertransformsisgivenby
S(3)∣z=−L=0, S(4)∣z=−L=0, S(5)∣z=−L=0, S∣z=0− =S∣z=0+. ∂2Tˆ =ζ2Tˆ, ζ=( Λxη2 + Λyξ2 + iωC ) 1/2 , (27)
(26) ∂z2 Λz Λz Λz
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-5
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |             |     |     |     |     |     |     |     |     | ARTICLE |     | scitation.org/journal/rsi |     |     |     |
| ---------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------------------- | --- | --- | --- |
| Scientific | Instruments |     |     |     |     |     |     |     |     |         |     |                           |     |     |     |
whichyieldsthefollowingsolution
|     |     |     | ⎧ ⎪⎪⎪⎪⎪ T ˆ e ζ 1 | ( z + L ), | z < | − L    |     |      |               |        |       |       |     |     |      |
| --- | --- | --- | ----------------- | ---------- | --- | ------ | --- | ---- | ------------- | ------ | ----- | ----- | --- | --- | ---- |
|     |     |     | s                 |            |     |        |     |      | Tˆ            | −Tˆ    | e−ζ2L |       |     |     |      |
|     |     | Tˆ  | ζ                 | z +e−ζ2z,  |     |        |     | (1+Λ | z,3 ζ 3 / G ) | b s s  |       | a+=Tˆ |     |     |      |
|     |     | =   | ⎨ a e             | 2 + a      | − L | < z<0, | a−= |      |               |        | ,     | s−a−, |     |     | (28) |
|     |     |     | ⎪⎪⎪⎪⎪ −           |            |     |        |     |      | e ζ 2 L − e   | − ζ 2L |       |       |     |     |      |
|     |     |     | ˆ                 | − ζ z      |     |        |     |      |               |        |       |       |     |     |      |
|     |     |     | T b s e           | 3 ,        | z > | 0      |     |      |               |        |       |       |     |     |      |
⎩
wherethesubscriptofΛx ,Λz ,C,andζbeing1,2,and3indicat- to changes of optical path length in the air with temperature is
| ingair,themetalcoating,andthebulkmaterial,respectively,Gthe |     |             |     |               |        |       |       | givenby27 |     |     |     |     |     |     |     |
| ----------------------------------------------------------- | --- | ----------- | --- | ------------- | ------ | ----- | ----- | --------- | --- | --- | --- | --- | --- | --- | --- |
| thermal boundary                                            |     | conductance | of  | the interface | of the | metal | coat- |           |     |     |     |     |     |     |     |
i n g a n d t h e b u l k m a t er i a l, Tˆ T ˆ a n d Tˆ Tˆ ar e so l v e d Tˆ
|     |     |     | b s ≡ | ∣z = 0 | s ≡ ∣ z | =− L |     |     |     |     | Zˆ  |     | dn air | s,  |     |
| --- | --- | --- | ----- | ------ | ------- | ---- | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
b y t ra n sf e r m a t r ix a p p r o a ch f o r h e a t c o n du c ti on i n s em i -in fi n i t e air(η,ξ,ω)=− (31)
dT ζ
air/metal coating/semi-infinite material system as detailed in the 1
literature.2,30
dnair
|          |             |     |             |     |           |     |         | where | is                                                          | the temperature |     | derivative | of  | the refractive | index of |
| -------- | ----------- | --- | ----------- | --- | --------- | --- | ------- | ----- | ----------------------------------------------------------- | --------------- | --- | ---------- | --- | -------------- | -------- |
| With the | temperature |     | field given | by  | Eq. (28), | the | general |       | dT                                                          |                 |     |            |     |                |          |
|          |             |     |             |     |           |     |         | airn  | air .Inaddition,attheair/metalcoatinginterface,changesinthe |                 |     |            |     |                |          |
solutionofthegoverningequationEq.(22)isgivenby
|     |     |     |     |     |     |     |     | phaseoftheFresnelreflectioncoefficientϕ |     |     |     |     |     | withtemperaturegive |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------------------------------- | --- | --- | --- | --- | --- | ------------------- | --- |
r
|     |     | 6   |     |     |     | 6   |     | theeffectivesurfacedisplacement,27 |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------------- | --- | --- | --- | --- | --- | --- | --- |
2(m,n)eλ2(n)(z+L)J
| −L<z<0:S(m)=∑Q |     |         |            |      | 2(n)+∑Q | 2(m,n) |       |     |     |     |            |     |           |     |      |
| -------------- | --- | ------- | ---------- | ---- | ------- | ------ | ----- | --- | --- | --- | ---------- | --- | --------- | --- | ---- |
|                |     | n =1    |            |      |         | n = 1  |       |     |     |     |            |     |           |     |      |
|                |     |         |            |      |         |        |       |     |     |     | Zˆ         | λ   | 1 d ϕ rTˆ |     |      |
|                |     |         | a−eζ2(z+L) |      | a+e−ζ2( | z + L) |       |     |     |     | r(η,ξ,ω)=− |     |           | s , | (32) |
|                |     | U       |            |      |         |        |       |     |     |     |            | 4   | π d T     |     |      |
|                |     | × 2(n)( |            |      | −       | ),     | (29a) |     |     |     |            |     |           |     |      |
|                |     |         | ζ 2−λ      | 2(n) | ζ 2+λ   | 2(n)   |       |     |     |     |            |     |           |     |      |
d ϕ
|     |     |     |     |     |     |     |     | whereλ | 1 isthewavelengthoftheprobebeam, |     |     |     |     | r thetemperature |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | -------------------------------- | --- | --- | --- | --- | ---------------- | --- |
|     |     | 3   |     |     |     |     |     |        |                                  |     |     |     |     | d T              |     |
z>0:S(m)=∑Q 3(m,n)eλ3(n)(z+L)J 3(n) d e r iv ati v e of t hephaseoftheFresnelreflectioncoefficient,aconstant
|     |     | n=1 |     |     |     |     |     | d e te | rm i n ed b y |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------------- | --- | --- | --- | --- | --- | --- |
Tˆ e−ζ3z
6
|                       |     | −    | Q 3(m,n)U                       | 3(n) | bs     | ,   | (29b) |     |            |     | κ     |           |     | κ            |      |
| --------------------- | --- | ---- | ------------------------------- | ---- | ------ | --- | ----- | --- | ---------- | --- | ----- | --------- | --- | ------------ | ---- |
|                       |     | ∑    |                                 | ζ    | λ 3(n) |     |       |     | ϕr=π+tan−1 |     | me ta | l )−tan−1 |     | me ta l ),   | (33) |
|                       |     | n =1 |                                 |      | 3+     |     |       |     |            | (   | n n   |           | ( n | n            |      |
|                       |     |      |                                 |      |        |     |       |     |            |     | air − | m etal    |     | air + m etal |      |
| wherem=1–6,thevectorJ |     |      | iscomposedofconstantstobedeter- |      |        |     |       |     |            |     |       |           |     |              |      |
minedbyboundarycondition;eachcolumnofthesix-by-sixmatrix where n and κ are the real part and imaginary part of the
|     |     |     |     |     |     |     |     |     | metal | metal |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----- | --- | --- | --- | --- | --- |
QisaneigenvectorofA−1B,withthecorrespondingcomponentof refractive index of the metal coating, respectively. Equation (33)
thevectorλbeingtheeigenvaluetowhichtheeigenvectorbelongs; assumesthatthemetalcoatingisopticallysemi-infinitefortheprobe
| thevectorU=Q−1AD.ThesubscriptofQ,λ,U,andJbeing2and |     |     |     |     |     |     |     | beam. |     |     |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
3 indicating the metal coating and the bulk material, respectively. The probe beam deflection contributed due to each surface
|           |        |                                            |     |     |     |     |     | displacement |     | Zˆ i(η,ξ,ω) | (where | i refers | to  | ani, air, or | r) is then |
| --------- | ------ | ------------------------------------------ | --- | --- | --- | --- | --- | ------------ | --- | ----------- | ------ | -------- | --- | ------------ | ---------- |
| NotethatQ | 3 andλ | 3 arearrangedsuchthattherealpartofthefirst |     |     |     |     |     |              |     |             |        |          |     |              |            |
calculatedinasimilarwayasdescribedfortheisotropicfreeexpan-
| three components |     | of λ 3 are | negative, | representing |     | wave propaga- |     |     |     |     |     |     |     |     |     |
| ---------------- | --- | ---------- | --------- | ------------ | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tionalongthepositivezdirection.Tomakethedeterminationofthe sion model. Inverse Fourier transforms are applied to obtain the
signofcomponentsofλ freefrominfluenceofnumericalerror,we surfacedisplacementinrealspace,
3
adoptthestrategyofincludingasmallimaginarypartintheelastic
const an ts, e .g .,b y m ul t ip ly i n g( 1 + i × 10 − 4 ) . 1 +∞ +∞
|     |     |     |     |     |     |     |     |     | Z˜ i(x,y,ω)= |     |     | Zˆ  | i(η,ξ,ω)ei(ηx+ξy)dξdη, |     | (34) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | ---------------------- | --- | ---- |
T o fi n d t h e s a m p l e s u rfa c e d i s p lacement Zˆ ani(η,ξ,ω) 2∫ ∫
|                        |     |                |     |     |     |     |     |     |     | (2 π) | 0   | 0   |     |     |     |
| ---------------------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
| ≡−uˆ z∣z=−L=−S(3)∣z=−L |     | ,theconstantsJ |     |     |     |     |     |     |     |       |     |     |     |     |     |
2 aredeterminedbysolving
the linear equations resulting from substitution of the general Bymakingthetransformsofvariables
| solution Eq. | (29) for | S in the | boundary | conditions |     | Eq. (26). | The |     |     |     |     |     |     |     |     |
| ------------ | -------- | -------- | -------- | ---------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
samplesurfacedisplacementisgivenby
|     |     |     |     |     |     |     |     |     |     | x=r | cos(φ), | y=r | sin(φ), |     | (35a) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------- | --- | ----- |
6
| Zˆ ani(η,ξ,ω)=−∑Q |     | 2(3,n)J | 2(n) |     |     |     |     |     |     |            |     |            |     |     |       |
| ----------------- | --- | ------- | ---- | --- | --- | --- | --- | --- | --- | ---------- | --- | ---------- | --- | --- | ----- |
|                   |     |         |      |     |     |     |     |     |     | η=kcos(ψ), |     | ξ=ksin(ψ), |     |     | (35b) |
n=1
|     |     | 6           |       | a      |      | a           |     |                            |     |     |     |     |     |     |     |
| --- | --- | ----------- | ----- | ------ | ---- | ----------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
|     |     |             |       |        | −    | +           |     |                            |     |     |     |     |     |     |     |
|     | −   | ∑ Q 2(3,n)U | 2(n)( |        | −    |             | ).  | thesurfaceslopeisfoundtobe |     |     |     |     |     |     |     |
|     |     |             |       | ζ 2− λ | 2(n) | ζ 2+ λ 2(n) |     |                            |     |     |     |     |     |     |     |
n = 1
(30)
|     |     |     |     |     |     |     |     |     | ∂           |     | 1   | +∞   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | ---- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | Z˜ i(r,φ,ω) |     |     | k2dk |     |     |     |
|     |     |     |     |     |     |     |     |     | ∂r          | =   | 2∫  |      |     |     |     |
The probe beam deflection due to changes in optical path (2π) 0
2π
l e n gt h w it h t e m p e ra tu re c a n b e re g a r d e d a s r e s u lti n g f r o m a n e ff e c - Zˆ i(k,ψ,ω)icos(ψ−φ)eikrcos(ψ−φ)dψ
|     |     |     |     |     |     |     |     |     |     | ×∫  |     |     |     |     | .   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
t iv e s ur fa c e d i sp la c em e nt . 27 T h e e ff e c t iv e s u r f a ce d i sp l a c em e n t d u e 0 ( 36)
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-6
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |     |             |     |     |     |     |     |     |     | ARTICLE | scitation.org/journal/rsi |     |     |     |
| ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | ------- | ------------------------- | --- | --- | --- |
| Scientific |     | Instruments |     |     |     |     |     |     |     |         |                           |     |     |     |
Following the approximation of convolution of the probe Toextendthemeasurementstofrequencies f abovetheupper
intensitywiththesurfaceslope,theprobebeamdeflectionangleis limit (100 kHz) of the quadrant-cell photoreceiver, we implement
givenby heterodynedetectionandmodulatethepumpatfrequency f,mod-
|     |     |     |     |     |     |     |     | ulatetheprobebeamatfrequency |     |     | f +f | ,anddetectthesignalat |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- | ---- | --------------------- | --- | --- |
dec
|     | θ˜  | C   | p ro be |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i(r ,φ ,ω)= t h e di f f e re n c e f r e qu e n c y f d e c .W e t y p ic a ll y s e t f de c = 5 k H z . T h e r e f er -
|     | 0   | 0   | 2 π 2 |     |     |     |     |                  |              |               |                   |                |           |                       |
| --- | --- | --- | ----- | --- | --- | --- | --- | ---------------- | ------------ | ------------- | ----------------- | -------------- | --------- | --------------------- |
|     |     |     |       |     |     |     |     | e n ce s i g n a | lf o r t h e | lo c k - in a | m pli fi e r is g | e n e r a te d | b y i n p | ut t in g t h e t w o |
|     | +∞  |     | 2π    |     |     |     |     |                  |              |               |                   |                |           | ®                     |
e−w 2k2/8k2dk Zˆ i(k,ψ,ω)icos(ψ−φ)eikrcos(ψ−φ)dψ, modulationsignalsintoafrequencymixer(Mini-Circuit ZAD-6+)
|     | ×∫  | 0   | ∫   |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0 0 andextractingthedifferencesignalatfrequency f withalowpass
|     |     |     |     |     |     |     |     | (37) |     |     |     |     | dec |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
filter(ThorlabsEF114).
where C is a material-independent constant on the order of Theprocedureoftheexperimentisasfollows:First,wefocus
probe
thepumpandprobebeamsonthesurfaceofthesamplebymov-
| unity, | w   | the 1/e2 radii | of  | the probe | beam, | r the | offset distance |     |     |     |     |     |     |     |
| ------ | --- | -------------- | --- | --------- | ----- | ----- | --------------- | --- | --- | --- | --- | --- | --- | --- |
0 0 ing the sample on the translation stage and focusing the optical
| between |     | the pump and | probe | beam, | and φ | the angle | of the | vec- |     |     |     |     |     |     |
| ------- | --- | ------------ | ----- | ----- | ----- | --------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
0 system on defects or dusts on the sample surface using the video
| tor | from | the center | of the | pump beam | to  | that of | the probe | beam |     |     |     |     |     |     |
| --- | ---- | ---------- | ------ | --------- | --- | ------- | --------- | ---- | --- | --- | --- | --- | --- | --- |
camera.Second,wealignthequadrant-cellphotoreceiverwiththe
| in  | the current | coordinate |     | system. | The MATLAB |     | codes for | the |     |     |     |     |     |     |
| --- | ----------- | ---------- | --- | ------- | ---------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
implementationoftheabovemodelsareavailablefordownloadat: probebeambyadjustingthetransversepositionofthephotoreceiver
https://zenodo.org/badge/latestdoi/529379931. until the sum signal of all cells is a maximum and the difference
|     |     |     |     |     |     |     |     | signal between | the           | upper | cells and lower | cells   | is zero. | Third, we     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------- | ------------- | ----- | --------------- | ------- | -------- | ------------- |
|     |     |     |     |     |     |     |     | align the      | pump beam     | with  | the probe       | beam by | rotating | the beam-     |
|     |     |     |     |     |     |     |     | splitter near  | the objective |       | lens until      | the two | beam     | spots overlap |
III.MEASUREMENTOFPROBEBEAMDEFLECTION
|     |     |     |     |     |     |     |     | as seen from | the | video camera | and | the lock-in | amplifier | yields |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ------------ | --- | ----------- | --------- | ------ |
The optics of the frequency-domain probe-beam-deflection zero signal. Fourth, we set the beam offset by rotating the beam-
(FD-PBD)systemareshowninFig.1(b).Theonlysignificantdiffer- splitterusingadifferentialmicrometer.Theproportionalityfactor
encebetweenourFD-PBDsystemandatypicalFDTRmeasurement betweenthebeamoffsetdistanceandthepositionofthemicrome-
system is our use of a quadrant-cell photoreceiver for detecting terhasbeenmeasuredbeforetheexperiment.Fora10×microscope
modulationsinbeamdisplacementinplaceofthesinglephotodi-
|     |             |               |     |     |           |            |     | objective | (focal length | of 20 | mm) and | the Newport |     | SL8A gimbal |
| --- | ----------- | ------------- | --- | --- | --------- | ---------- | --- | --------- | ------------- | ----- | ------- | ----------- | --- | ----------- |
| ode | or balanced | photoreceiver |     | for | detecting | modulation | of  | beam      |               |       |         |             |     |             |
mount,beamoffsetis4.9per10μmmovementofthemicrometer
intensity. Two free-space diode lasers at a wavelength of 660 and intheverticaldirection.Finally,wecollectthein-phaseandout-of-
640nmareusedasthepumpbeamandprobebeam,respectively. phasesignalsataseriesofmodulationfrequenciesusingthelock-in
| Thetwolaserbeamsarefocusedbytheobjectivelensandincident |        |             |          |     |        |           |        | amplifier. |     |     |     |     |     |     |
| ------------------------------------------------------- | ------ | ----------- | -------- | --- | ------ | --------- | ------ | ---------- | --- | --- | --- | --- | --- | --- |
| on                                                      | the Al | coated bulk | material | at  | normal | incidence | with a | beam       |     |     |     |     |     |     |
offsetalongtheverticaldirection.Withthepumpbeammodulated
| at  | frequency | f, the | heating | due to | absorption | by  | the Al coating |     |     |     |     |     |     |     |
| --- | --------- | ------ | ------- | ------ | ---------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
IV.RESULTSANDDISCUSSION
createselasticdeformationofthesamplesurfaceandconsequently
an angular deflection of the probe beam along the vertical direc- A.AnalysisofcalculatedPBDsignal
tionsynchronouswiththemodulationfrequency.Afterthereflected As shown in Fig. 2, the probe beam deflection angles (PBD)
probe beam passes back through the objective lens, this angular are calculated using the full model [Eq. (37) with C 1] for
probe =
deflectionisconvertedtoatransversedisplacementalongthever- four representative samples (polystyrene, SrTiO 3 , MoS 2 , and Au)
ticaldirection,whichismeasuredbythedifferencesignal(between measured in air. The real part and imaginary part of the calcu-
θ˜
theuppercellsandlowercells)ofthequadrant-cellphotoreceiver, lated complex number are the in-phase and out-of-phase PBD
i
whichhasbeenalignedwiththeprobebeam.Withthissignalasthe (in unit of μrad), respectively. Three sources of PBD are present,
inputandthemodulationsignalofthepumpbeamasthereference, i.e.,surfacedeformation(inred),changesofopticalpathlengthin
a lock-in amplifier yields the in-phase signal X and out-of-phase air(inblue),andchangesofthephaseofthereflectioncoefficient
signalYatfrequency f. (in green).Figure 2(a) showsPBD forpolystyrene, an amorphous
Duetothefinitebandwidthofthequadrant-cellphotoreceiver, polymer with a low thermal conductivity of 0.156 W/(m K). Due
the frequency dependence of the measured signal contains signif- 10−6 K−1,
|       |               |     |          |               |     |               |     | to the high | coefficient | of thermal | expansion |     | α T = 73 | ×   |
| ----- | ------------- | --- | -------- | ------------- | --- | ------------- | --- | ----------- | ----------- | ---------- | --------- | --- | -------- | --- |
| icant | contributions |     | from the | quadrant-cell |     | photoreceiver | at  | high        |             |            |           |     |          |     |
thePBDduetosurfacedeformationcompletelydominatesthetotal
™
frequencies,>1kHzfortheNewport 2901quadrant-cellphotore- PBD.Figure2(b)showsPBDforcubicSrTiO 3 (100),anoxidecrys-
ceiver.ToextractthetruePBDsignal,wedividethecomplexsignal talwithathermalconductivityof11.0W/(mK).Duetothein-plane
X+iY ateach f bytheresponseofthequadrant-cellphotoreceiver anisotropy of elastic constants, the PBD due to surface deforma-
measuredatthesamef.Weobtaintheresponseofthephotoreceiver tion is dependent on the in-plane orientation of beam offset. It is
as follows: First, we block the probe laser and remove short-pass assumed here that the beam offset is along [010]. With α 10.4
T =
opticalfiltertodetectthemodulatedpumplaserusingthequadrant- 10−6 K−1, the PBD due to surface deformation still dominates
×
cellphotoreceiver.Second,wecollectthecomplexsignalfromthe the total PBD. Figure 2(c) is for bulk hexagonal MoS , a material
2
lock-in amplifier with the signal from quadrant-cell photoreceiver with highly anisotropic thermal expansion, thermal conductivity,
as the input and the modulation signal of the pump beam as the andelasticconstants.Duetothelowcoefficientofthermalexpan-
sionalongtheradialdirection(5.8×10−6K−1),PBDduetosurface
| reference. |     | Finally, the | frequency | response |     | of the | photoreceiver | is  |     |     |     |     |     |     |
| ---------- | --- | ------------ | --------- | -------- | --- | ------ | ------------- | --- | --- | --- | --- | --- | --- | --- |
obtainedbynormalizingthiscomplexsignalbyitsvalueinthelow deformationisnolongerlargeenoughtodominatethetotalPBD,
frequencylimit. withthePBDduetoairalsoplayinganimportantrole.Figure2(d)
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-7
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|     |     |     |     |     |     | ARTICLE | scitation.org/journal/rsi |     |     |
| --- | --- | --- | --- | --- | --- | ------- | ------------------------- | --- | --- |
Scientific Instruments
FIG.2.Calculatedin-phaseandout-of-
phasePBDintheair:(a)32nmAlcoated
polystyrene,(b)32nmAlcoatedSrTiO
3
|     |     |     |     |     |     |     | (100) with | beam offset along | [010], (c) |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ----------------- | ---------- |
|     |     |     |     |     |     |     | 32 nm Al   | coated MoS (001), | and (d)    |
2
|     |     |     |     |     |     |     | bare Au | (100) with beam offset | along |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---------------------- | ----- |
[010].Pumpandprobebeam1/e2
radii
|     |     |     |     |     |     |     | w =8.3μm,beamoffsetr | =19.6μm.        |          |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --------------- | -------- |
|     |     |     |     |     |     |     | 0                    | 0               |          |
|     |     |     |     |     |     |     | The heating          | power is chosen | for each |
samplesuchthatthemaximumactem-
peratureexcursionequals3K.
showsPBDforbareAu,acubiccrystalmetalwithahighthermal diffusivityandcoefficientofthermalexpansion.Thepeakfrequency
conductivity of 315 W/(m K). As exemplified by Au, metals can of the PBD due to surface deformation scales, to a good approxi-
be measured without metal coating, since they are reflective and mation, with the in-plane thermal diffusivity of the bulk material.
absorptivewiththeopticalabsorptiondepthmuchsmallerthanthe This makes it possible to measure the thermal conductivity with-
laser beam radii. Calculation of PBD for bare metal can be done out knowing the experimental parameters that only influence the
using the same formalism as that described above with the metal magnitudeofthesignal,forexample,theincidentlaserpowerand
coatingsettothesamematerialasthebulksample. coefficientofopticalabsorption.Inaddition,asexpected,thepeak
To gain insight on the dependence of the PBD signal on valueofPBDduetoairandreflectioncoefficientdoesnotvarysig-
materials parameters, the frequency and value of the peak of the nificantlywiththetypeofmaterialunderinvestigation,whilePBD
out-of-phase PBD are listed in Table I, together with the thermal due to surface deformation scales with the coefficient of thermal
TABLEI.Thefrequencyandvalueofthepeakofout-of-phasePBDinFig.2andmaterialsparameters(w 0 =8.3μm,r 0 =19.6μm).
|     | Polystyrene |     | SrTiO |     |     | MoS |     | Au  |     |
| --- | ----------- | --- | ----- | --- | --- | --- | --- | --- | --- |
|     |             |     |       | 3   |     | 2   |     |     |     |
f (kHz) PBD(μrad) f (kHz) PBD(μrad) f (kHz) PBD(μrad) f (kHz) PBD(μrad)
| Surfacedeformation | 0.23 | 56.79 | 6.7 | 7.57 | 60  |     | 2.69 | 212 | 13.02 |
| ------------------ | ---- | ----- | --- | ---- | --- | --- | ---- | --- | ----- |
Reflectioncoefficient 2.36 −0.09 10.8 −0.12 108 −0.12 302 −0.01
| Air              | 1.63  | 0.41  | 9.6   | 0.53 | 37                        |     | 0.56 | 51   | 0.54  |
| ---------------- | ----- | ----- | ----- | ---- | ------------------------- | --- | ---- | ---- | ----- |
| Total            | 0.23  | 57.06 | 6.7   | 7.97 | 53                        |     | 3.12 | 212  | 13.34 |
| D=Λ/C(×10−6m2/s) | 0.12a |       |       | 4.0b | In/through-plane42/2.5c   |     |      | 127d |       |
| α (10−6/K)       | 73e   |       | 10.4f |      | In/through-plane5.8/11.3g |     |      | 14.2 |       |
T
aReference36.
bReference37.
cReference14.
dReference40.
eReference35.
fReference38.
gReference39.
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-8
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |     |             |     |     |     |     |     |     |     | ARTICLE |     | scitation.org/journal/rsi |     |     |     |
| ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------------------- | --- | --- | --- |
| Scientific |     | Instruments |     |     |     |     |     |     |     |         |     |                           |     |     |     |
expansion.Thisobservationmotivatesthefollowingestimateofthe beseenfromEqs.(14)and(17),wherethePoissonratioandcoef-
orderofmagnitudeofthePBDangleduetosurfacedeformation, ficient of thermal expansion coefficient only enter the results as
prefactors.Tohaveasenseoftheapplicabilityoftheisotropicfree
θ≈α ΔT, (38) thermal expansion model, its error is evaluated by fitting it to the
T
PBDdatageneratedbythefullmodelandthenmonitoringtheerror
whereΔTisactemperatureexcursion(i.e.,theamplitudeofsurface
|     |     |     |     |     |     |     |     | of the fitted | thermal | conductivity | (Fig. | 3). | Due to | the symmetry |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------- | ------------ | ----- | --- | ------ | ------------ | --- |
temperatureriseatmodulationfrequency).
ofthecrystalstructure,thePBDandconsequentlythefittedther-
TocheckEq.(38),wefixΔT =3Kinthelowfrequencylimit malconductivityofc-planesapphire,MoS (001),andBi Se (001)
|     |     |     |     |     |     |     |     |     |     |     |     | 2   |     | 2   | 3   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(foreachsample,theheatingpowerhasbeenchosensuchthatthe areindependentofthein-planeorientationofbeamoffset.Thisis
amplitude of surface temperature oscillation in the low frequency not the case for cubic crystals, for which a bar is used to indicate
limit is equal to 3 K), and therefore, Eq. (38) gives an estimate therangeoffittedthermalconductivitywithacircleindicatingthe
of 220, 31, 23, and 43 μrad for polystyrene, SrTiO , MoS (with averageofthesefittedvalues.
|     |     |     |     |     |     | 3   | 2   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
α = 2 α T,in+ 1 α ), and Au, respectively. These estimates Inthisanalysis,thematerialsareassumedtobemeasuredin
| T   | 3   | 3 T,through |     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
comparewellintermsoforderofmagnitudewiththecalculations a vacuum to avoid the contribution coming from the PBD signal
ofthefullmodelof174,18,6,and31μradshowninFig.2except
|                            |     |     |     |                                  |     |     |     | generated                                                 | by the | temperature | field | in the | air above | the | sample. |
| -------------------------- | --- | --- | --- | -------------------------------- | --- | --- | --- | --------------------------------------------------------- | ------ | ----------- | ----- | ------ | --------- | --- | ------- |
| forthehighlyanisotropicMoS |     |     |     | .Notethattheisotropicfreethermal |     |     |     |                                                           |        |             |       |        |           |     |         |
|                            |     |     | 2   |                                  |     |     |     | Otherwise,thefactthatthesimplifiedmodelneglectsthePBDcon- |        |             |       |        |           |     |         |
expansionmodelgives177,20,5,and27μrad,respectively,nearly
|     |     |     |     |     |     |     |     | tribution | from the | air would | have | caused | a noticeable | error | for |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | -------- | --------- | ---- | ------ | ------------ | ----- | --- |
identicaltotheresultsofthefullmodel. materials with relatively small α such as borosilicate glass and
T
To compare the magnitude of the signals measured by the MoS . Furthermore, we set the Al coating thickness to 32 nm to
2
FD-PBD system with that of FDTR, we convert the probe beam reduce the effects of the metal coating on the deformation of the
deflection θ to the PBD lock-in-amplifier signal normalized by samplesurfacewhileensuringthatlessthan1%ofthepumplaser
the sum signal of the photoreceiver. After the objective lens, the powerentersthebulkmaterial.
transversedisplacementoftheunfocusedprobebeamis The error inherent in the simplified model is less than ∼6%
forthisselectionofmaterialsandmeasurementconditions.Awide
|     |     |     | d=θf | ,   |     |     | (39) |     |     |     |     |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
0 range of applicability of the simplified model is also suggested by
where f isthefocallengthoftheobjective.Theintensityprofileof
0
theunfocusedGaussianprobebeamis
|        |                   | e−2r2/w2 |                        | 2 P |        | λ f   |         |     |     |     |     |     |     |     |     |
| ------ | ----------------- | -------- | ---------------------- | --- | ------ | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|        |                   | I(r)=I   | ,                      | I   | 1 , w= | 1 0,  | (40)    |     |     |     |     |     |     |     |     |
|        |                   | 1        |                        | 1=  | 2      |       |         |     |     |     |     |     |     |     |     |
|        |                   |          |                        | π w |        | π w 0 |         |     |     |     |     |     |     |     |     |
| whereP | isthetotalpower,I |          | thepeakintensity,wandw |     |        |       | the1/e2 |     |     |     |     |     |     |     |     |
|        | 1                 |          | 1                      |     |        |       | 0       |     |     |     |     |     |     |     |     |
radiioftheunfocusedandfocusedprobebeam,respectively.With
d≪w,theratioofinterest,i.e.,thedifferenceofpower(betweenthe
uppercellsandlowercells)overthetotalpowerisgivenby
|     |     | 8 1/2d |       | w             |     |     |      |     |     |     |     |     |     |     |     |
| --- | --- | ------ | ----- | ------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |        | =(8π) | 1/2 0θ=65.0θ, |     |     | (41) |     |     |     |     |     |     |     |     |
|     |     | ( π )  | w     | λ             |     |     |      |     |     |     |     |     |     |     |     |
1
| withλ     | 1=640nmandw |                | 0=8.3μm. |                 |            |             |            |     |     |     |     |     |     |     |     |
| --------- | ----------- | -------------- | -------- | --------------- | ---------- | ----------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
|           | Using       | Eq. (38), this | ratio,   | i.e., the       | normalized | PBD         | signal, is |     |     |     |     |     |     |     |     |
| estimated | to          | be 65α ΔT.     | For      | most materials, |            | α is larger | than 5     |     |     |     |     |     |     |     |     |
|           |             | T              |          |                 |            | T           |            |     |     |     |     |     |     |     |     |
×10−6K−1,whichgivesanormalizedPBDsignal>3×10−4K−1ΔT.
Forcomparison,thecorrespondingvalueinanFDTRmeasurement
1dRΔT.Amongthecommoncombinationofmetalcoat-
isgivenby
RdT
ingandwavelengthofthelaser,Auatthewavelengthof532nmgives
| themaximumvalueof |     |     | 1dRΔT=3×10−4K−1ΔT.20Thus,themag- |     |     |     |     |     |     |     |     |     |     |     |     |
| ----------------- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
RdT
nitudeofthePBDsignalisgenerallylargerthanthatofFDTR,and
moreimportantly,independentofthechoiceofmetalcoatingand
laserwavelength.
FIG.3.Calculatederrorofthermalconductivityfittedusingtheisotropicfreether-
malexpansionmodel.ThefullmodelisusedtogeneratethePBDdataforfitting.
B.Applicabilityoftheisotropicfreethermal
|     |     |     |     |     |     |     |     | Thesapphirehasc-plane(0001)surfaceorientation,hexagonalcrystal(MoS |     |     |     |     |     |     | 2 ) |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- |
expansionmodel andtrigonalcrystal(Bi Se )have(001)orientation.Cubiccrystals(YSZ,SrTiO ,
|     |                                                        |     |     |     |     |     |     |           |                                                       | 2 3 |     |     |     |     | 3   |
| --- | ------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --------- | ----------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|     |                                                        |     |     |     |     |     |     | CaF ,KTaO | ,MgO,Si,Al,andAu)have(100)orientation,forwhichthebars |     |     |     |     |     |     |
|     | Forextractingthermalconductivitybyfittingtothemeasured |     |     |     |     |     |     | 2         | 3                                                     |     |     |     |     |     |     |
indicatetherangeoffittedthermalconductivityforallpossiblein-planeorienta-
PBDdata,theisotropicfreethermalexpansionmodelispreferred
tionsofbeamoffsetwhilethecirclesindicatetheaverageofthefittedvalues.
comparedwiththefullmodel,astheelasticconstantsandthermal
|     |     |     |     |     |     |     |     | w 0 =8.3μm,r | 0 =19.6μm. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ---------- | --- | --- | --- | --- | --- | --- |
expansioncoefficientofthebulkmaterialarenotneeded.Thiscan
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-9
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|     |     |     |     |     |     | ARTICLE | scitation.org/journal/rsi |     |     |
| --- | --- | --- | --- | --- | --- | ------- | ------------------------- | --- | --- |
Scientific Instruments
thecalculationofitstheerrorsasafunctionofmaterialproperties. conductivityΛr ,through-planethermalconductivityΛz ,volumetric
Figure S1 shows that the error due to neglecting the PBD con- heatcapacityCofSrTiO ;thicknessL ,thermalconductivityΛ ,
|     |     |     |     |     |     |     | 3   | Al  | Al  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tribution from the air is within 2% for most polymeric materials andvolumetricheatcapacityC ofAl;thermalboundaryconduc-
Al
(α 50 10−6 K−1),35 and within 6% for most non-polymeric tanceofAl/SrTiO interfaceG;pumpandprobebeamradiiw ;and
| T > ×                    |     |                              |     |     |     | 3   |     |     | 0   |
| ------------------------ | --- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
| materials(D>0.5mm2/s)ifα |     | >6×10−6K−1.Notethatthiserror |     |     |     |     |     |     |     |
T the beam offset r 0 . By comparison of the first row [Figs. 4(a) and
canbereadilyremovedbyperformingexperimentswiththesample 4(b)]withw 0=8.3μm,r 0=19.6μmandthesecondrow[Figs.4(c)
inavacuumchamber.FigureS2showsthattheerrorduetoneglect- and4(d)]withw 0=8.3μm,r 0=9.8μm,itisseenthatwithhigher
ing effects of the Al coating on surface deformation is within 7% ratio of r /w , sensitivity to w is lower while sensitivity to r is
|     |     |     |     |     | 0   | 0   | 0   |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
formostpolymericmaterials(α >50×10−6K−1)ifE>100MPa, higher.Sincebeamoffsetr canbemeasuredatahigheraccuracy
|     |     | T   |     |     |     |     | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and within 6% for most non-polymeric materials (E > 10 GPa) if thanthebeamradiiw ,w =8.3μm,r =19.6μmshouldreduce
|     |     |     |     |     |     |     | 0 0 | 0   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
α >5×10−6 K−1.Afurtherconsequenceofthiserroranalysisis thetotaluncertaintyduetotheuncertaintyofparameters.Forcom-
T
thatwhenusingthefullmodel,uncertaintiesintheelasticconstants parison, the sensitivity of the FDTR signal of the same material
and thermal expansion coefficient have only a small effect on the undertypicalmeasurementconditionsisshowninFig.S3.Compar-
accuracyofthefittedthermalconductivity. isonwithFigs.4(a)and4(b)showsthatwitharelativelylargeratio
ofbeamoffsetandbeamradii,FD-PBDsignificantlyimprovesthe
C.Sensitivityanduncertainty sensitivitytothermalconductivityascomparedwithsensitivityto
beamradii.
ToquantifythesensitivityofthePBDangletotheparameters
|     |     |     |     |     | NotethatforSrTiO |     | ,Λr=Λz ,butthesensitivitytoΛr |     | issig- |
| --- | --- | --- | --- | --- | ---------------- | --- | ----------------------------- | --- | ------ |
in the model, we calculate the sensitivity of in-phase PBD angle, 3
Re(θ˜ Im(θ˜ n i fi c a nt l y la r g er tha n t h es e n s it iv i t y t o Λ a tm o s t f r e q u e n c i e s . T h e
iso−free), and out-of-phase PBD angle, iso−free), to a para- z
|     |     |     |     | r e a s o | n i s th a | t P BD is | p r im a r il y d e p e n d | e nt o n th e r a d | i a l d e ri v a t i v e o f |
| --- | --- | --- | --- | --------- | ---------- | --------- | --------------------------- | ------------------- | ---------------------------- |
meterxintheisotropicfreethermalexpansionmodel[Eq.(17)]as
temperatureandisthusprimarilysensitivitytothein-planethermal
definedby
diffusion.Partlyduetothesamereason,sensitivitytothethermal
dRe(θ˜ b o u n d a r yc on d u c ta n c e G is n ea r ly z e r o . T h e re a s o n f or t he lo w s e n -
e)/In
|     | S   | is o− f re max , | (42a) |     |     |     |     |     | √   |
| --- | --- | ---------------- | ----- | --- | --- | --- | --- | --- | --- |
in= d x x si ti v it y t o G is t h e l a rg e th e rm a l p e n e tr a t io n d e p t h ∼ d p = D / π f
/
|     |     |     |     | (14μmatout-of-phasepeakfrequency |     |     |     | f =6.7kHz). |     |
| --- | --- | --- | --- | -------------------------------- | --- | --- | --- | ----------- | --- |
dIm(θ˜ iso−free)/Out T o q u a n t if y t h e u n ce r ta in ty o f t he r m a lc o n du ct i vi t y d u e t o th e
max
S out= , (42b) param e te r s , u n c e r ta in t y d u e to e a c h p a ra m e t er x i s c a lc u l at e d a s
dx/x
|     |     |     |     | follows: | The | PBD data | are first calculated | using the | isotropic free |
| --- | --- | --- | --- | -------- | --- | -------- | -------------------- | --------- | -------------- |
where In and Out are the in-phase PBD angle and out-of- thermalexpansionmodelwiththevalueofxincreasedbyitsuncer-
| max | max |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
phasePBDanglewithmaximummagnitudeinthefrequencyrange tainty. The thermal conductivity is then extracted from this PBD
studied. For an Al coated SrTiO 3 sample, as shown in Fig. 4, S in data by fitting using the same model with the normal value of x.
andS out arecalculatedforparameterxasfollows:in-planethermal Theuncertainty ofthermalconductivitydue totheuncertainty of
FIG.4.CalculatedsensitivityandPBDof
|     |     |     |     |     |     |     | 32nmAlcoatedSrTiO |     | (100)invacuum |
| --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------------- |
3
|     |     |     |     |     |     |     | using                    | the isotropic free | thermal expan- |
| --- | --- | --- | --- | --- | --- | --- | ------------------------ | ------------------ | -------------- |
|     |     |     |     |     |     |     | sionmodel:(a)and(b)withw |                    | =8.3μm,        |
0
|     |     |     |     |     |     |     | r 0 =    | 19.6 μm; (c) | and (d) with |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------ | ------------ |
|     |     |     |     |     |     |     | =8.3μm,r | =9.8μm.      |              |
|     |     |     |     |     |     |     | w 0      | 0            |              |
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-10
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |             |     |     |     |     |     |     |     | ARTICLE |     | scitation.org/journal/rsi |     |     |
| ---------- | ----------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------------------- | --- | --- |
| Scientific | Instruments |     |     |     |     |     |     |     |         |     |                           |     |     |
TABLEII.Parametersanduncertaintiesforuncertaintyanalysis. higher uncertainty of w than r (see Table II). We highlight the
|     |     |     |     |     |     |     |     |     | 0   |     | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
featureofFD-PBDintermsofreducingtheuncertaintyduetobeam
| C   | Λ   | C   | L   | w   | r   | G   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Al Al Al 0 0 radii by comparing with FDTR, as shown in Fig. S4. Comparison
withthesolidbluecurveinFig.5showsthatwitharelativelylarge
| 2   | 165 | 2.42 | 32  | 8.3 | 19.6 | 40  |     |     |     |     |     |     |     |
| --- | --- | ---- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
MJ/(m3K) W/(mK) MJ/(m3K) nm μm μm MW/(m2K) ratio of beam offset and beam radii (w 0 = 8.3 μm, r 0 = 19.6 μm),
3% 5% 3% 5% 8% 2% 50% FD-PBDreducestheuncertaintyduetobeamradiibyanorderof
magnitude.
D.FittingtomeasuredPBDsignal
xisevaluatedastheerrorofthefittedthermalconductivity.With Toprovideareal-worldexample,weplotasFig.6(a)thebest
the values and uncertainties of parameters in Table II, the calcu- fitofthemeasuredPBDsignalofAlcoatedSrTiO totheisotropic
3
freethermalexpansionmodelwiththethermalconductivityasthe
| lated uncertainties | of  | thermal conductivity |     | are shown | in  | Fig. 5. A |     |     |     |     |     |     |     |
| ------------------- | --- | -------------------- | --- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
onlyfittingparameter(duringthefitting,in-phaseandout-of-phase
largeuncertaintyisassumedforthermalboundaryconductanceG,
|     |     |     |     |     |     |     | PBD signal | are first | divided | by  | their respective | maximum | magni- |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --------- | ------- | --- | ---------------- | ------- | ------ |
consideringitssignificantvariationwithsurfacepreparation.
tudeinthefrequencyrange).Intotal,50datapointsarecollected
| Three | different | ways of fitting | are | considered, | i.e., | fitting to |     |     |     |     |     |     |     |
| ----- | --------- | --------------- | --- | ----------- | ----- | ---------- | --- | --- | --- | --- | --- | --- | --- |
both in-phase and out-of-phase PBD (lines), only in-phase PBD overafrequencyrangeofafactorof100,fromafrequencytentimes
(opencircles),andonlyout-of-phasePBD(filledcircles).Thetotal smallerthanthepeakintheout-of-phasesignaltothefrequencyten
uncertainty(inblack)isthesquarerootofthesumofthesquareof timeslargerthanthepeak.Theparametersusedinthefittinginclude
J/(m3
uncertaintiesofallparameters.Fittingtobothin-phaseandout-of- Λ air = 0.028 W/(m K), C air = 1192 K) of air; L = 85 nm,
Al
phase PBD gives a total uncertainty roughly constant at 5% when Λ =165W/(mK),C =2.42MJ/(m3 K);pumpandprobebeam
|     |     |     |     |     |     |     | Al  |     | Al  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
thermal conductivity varies within 0.1–300 W/(m K). The uncer- 1/e2radiiw 0=8.3μm,beamoffsetr 0=9.8μm;G=40MW/(m2K),
|                        |     |                                     |     |     |     |     | C=2.74MJ/(m3 | K)forSrTiO |     | .Nearlyperfectagreementbetween |     |     |     |
| ---------------------- | --- | ----------------------------------- | --- | --- | --- | --- | ------------ | ---------- | --- | ------------------------------ | --- | --- | --- |
| taintyofthebeamoffsetr |     | 0 isidentifiedasthedominantsourceof |     |     |     |     |              |            |     | 3                              |     |     |     |
thefittingcurveandthemeasuredsignalisfound,yieldingthether-
| thetotaluncertainty,duetothehighestsensitivitytor |     |     |     |     | 0 (whenusing |     |                        |     |     |                                |     |     |     |
| ------------------------------------------------- | --- | --- | --- | --- | ------------ | --- | ---------------------- | --- | --- | ------------------------------ | --- | --- | --- |
|                                                   |     |     |     |     |              |     | malconductivityofSrTiO |     |     | Λ=10.4W/(mK),only5%smallerthan |     |     |     |
w 0 = 8.3 μm, r 0 = 19.6 μm). If using w 0 = 8.3 μm, r 0 = 9.8 μm 3
theacceptedvalueof11.0W/(mK).
| instead,theuncertaintyofw |     | 0 willbecomethedominantsourceof |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
totaluncertaintyandresultinalargertotaluncertaintyduetothe The normalized PBD signal given by Eq. (41) is equal to the
|     |     |     |     |     |     |     | ratio of the | amplitude | of  | the PBD | signal, | V, over | the sum signal |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --------- | --- | ------- | ------- | ------- | -------------- |
ofallcellsofthequadrant-cellphotoreceiver,SUM,thusgivingthe
relation,
|     |     |     |     |     |     |     |     |              |      | V/SUM=65.0θ, |               |          | (43)     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ---- | ------------ | ------------- | -------- | -------- |
|     |     |     |     |     |     |     | The | experimental | data | in           | Fig. 6(a) are | measured | with SUM |
=0.842V.Therefore,atypicalmagnitudeofPBDsignal∼100μV
|     |     |     |     |     |     |     | inFig. 6(a)corresponds |     |     | toa PBDangle | θ   | ∼ 2 μrad. | Thissignalis |
| --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | ------------ | --- | --------- | ------------ |
accompaniedbyasteadystatetemperatureriseduetopumplaser
∼1.0KandactemperatureexcursionofΔT∼0.8Katthelowerend
ofthefrequencyrange(ascalculatedusingthemeasuredabsorbed
|     |     |     |     |     |     |     | powerofpumplaserP |     | 0=0.36mW).Withthetimeconstantofthe |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ---------------------------------- | --- | --- | --- | --- |
lock-inamplifiersetto1s,datacollectiontakes5sateachfrequency
|     |     |     |     |     |     |     | and250sintotal,whileat |     |     | f >4kHz,thenoiseofin-phaseandout- |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | --------------------------------- | --- | --- | --- |
of-phasesignal(asmeasuredbythestandarddeviation)is∼0.1μV,
i.e.,∼2nradaccordingtoEq.(43).Thisnoiseisequaltothatmea-
suredatthelimitofthepowerofprobebeamapproachingzero,and
issupposedtooriginatefromtheelectronicnoiseofthequadrant-
|     |     |     |     |     |     |     | cellphotoreceiverandthelock-inamplifier.At |                                           |     |     |     | f <1kHz,thenoise |     |
| --- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | ----------------------------------------- | --- | --- | --- | ---------------- | --- |
|     |     |     |     |     |     |     | scalesas1/f                                | andincreaseswiththepoweroftheprobebeam.We |     |     |     |                  |     |
concludethatthePBDsignalhasanexcellentsignal-to-noiseratio
andissuitableforhighthroughputmeasurement.
InFig.6(b),wecomparethermalconductivitiesmeasuredby
|     |     |     |     |     |     |     | FD-PBD with | accepted | values |     | for selected | materials | that span a |
| --- | --- | --- | --- | --- | --- | --- | ----------- | -------- | ------ | --- | ------------ | --------- | ----------- |
FIG.5.Calculateduncertaintyofthermalconductivityduetotheuncertaintyof
|     |     |     |     |     |     |     | factorof3000inthermalconductivity |     |     |     | Measuredthermalconduc- |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------------------------------- | --- | --- | --- | ---------------------- | --- | --- |
inputparametersusingtheisotropicfreethermalexpansionmodel.Lines,open
|     |     |     |     |     |     |     | tivities agree | well | with the | accepted | values | except | for borosilicate |
| --- | --- | --- | --- | --- | --- | --- | -------------- | ---- | -------- | -------- | ------ | ------ | ---------------- |
circles,andfilledcirclesrepresentfittingtobothin-phaseandout-of-phase,only
in-phase,andonlyout-of-phasePBD.Eachcolorindicatesuncertaintyduetoone glass.Therefore,thefullmodelisusedtofitthesamesetofmeasured
| sourcewhiletheblackindicatesthetotaluncertainty.UncertaintiesduetoC |     |     |     |     |     | and |          |                  |     |        |                  |     |                 |
| ------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | -------- | ---------------- | --- | ------ | ---------------- | --- | --------------- |
|                                                                     |     |     |     |     |     | Al  | PBD data | for borosilicate |     | glass, | and the accuracy |     | of the measure- |
Garenegligibleandomittedfromtheplot.Valuesofinputparametersandtheir
mentisgreatlyimprovedasshownbythetriangleforborosilicate.
uncertaintiesarelistedinTableII.
Weattributetherelativelylargeerroroftheisotropicfreethermal
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-11
PublishedunderanexclusivelicensebyAIPPublishing

Review of
|            |             |     |     |     | ARTICLE | scitation.org/journal/rsi |                       |       |
| ---------- | ----------- | --- | --- | --- | ------- | ------------------------- | --------------------- | ----- |
| Scientific | Instruments |     |     |     |         |                           |                       |       |
|            |             |     |     |     |         | FIG. 6. (a)               | PBD signal of 85      | nm Al |
|            |             |     |     |     |         | coatedSrTiO               | 3 measuredinairandthe |       |
bestfittingusingtheisotropicfreether-
|     |     |     |     |     |     | mal expansion | model with the         | thermal |
| --- | --- | --- | --- | --- | --- | ------------- | ---------------------- | ------- |
|     |     |     |     |     |     | conductivity  | as the free parameter; | (b)     |
|     |     |     |     |     |     | Comparison    | of the measured        | thermal |
conductivityusingtheisotropicfreether-
|     |     |     |     |     |     | mal expansion | model (circles) | and the |
| --- | --- | --- | --- | --- | --- | ------------- | --------------- | ------- |
fullmodel(triangles,onlyforpolystyrene
andborosilicateglass)withacceptedval-
|     |     |     |     |     |     | ues for selected   | materials. All | materi- |
| --- | --- | --- | --- | --- | --- | ------------------ | -------------- | ------- |
|     |     |     |     |     |     | als are measured   | in air with    | ∼85 nm  |
|     |     |     |     |     |     | Al coating (except | Al and Au,     | which   |
|     |     |     |     |     |     | have no metal      | coating), w =  | 8.3 μm, |
0
r =9.8μm.
0
expansionmodelfortheborosilicateglasssampletothecombina- ACKNOWLEDGMENTS
tionofthesmallthermalexpansioncoefficient,thecontributionof
ThisresearchwassupportedbytheNSFthroughtheUniver-
airtothePBDsignal,andthesignificanteffectsoftherelativelythick
sityofIllinoisatUrbana-ChampaignMaterialsResearchScienceand
Alfilm(87nm)onthesurfacedeformation.Wealsocheckedthefull
EngineeringCenterGrantNo.DMR-1720633.
modelforfittingthedataforpolystyrene.Thefullmodelgivesessen-
| tially the | same value of thermal | conductivity | as the isotropic free |     |     |     |     |     |
| ---------- | --------------------- | ------------ | --------------------- | --- | --- | --- | --- | --- |
thermal expansion model. As an indicator of the overall accuracy AUTHORDECLARATIONS
ofthemeasurement,therootmeanssquareoftherelativedeviation
ConflictofInterest
ofthemeasuredvaluesfromtheacceptedvaluesis5.7%.
Theauthorshavenoconflictstodisclose.
V.CONCLUSION
AuthorContributions
| In summary, | we developed | a frequency-domain | probe beam |     |     |     |     |     |
| ----------- | ------------ | ------------------ | ---------- | --- | --- | --- | --- | --- |
deflection (FD-PBD) method for the measurement of the thermal JinchiSun:Conceptualization(supporting);Datacuration(equal);
conductivity of bulk materials. We derived a simplified model for Formalanalysis(equal);Investigation(equal);Methodology(equal);
probebeamdeflection,theisotropicfreethermalexpansionmodel, Software (equal); Visualization (equal); Writing – original draft
whichallowsmeasurementofthermalconductivitywithoutknow- (equal); Writing – review & editing (equal). Guangxin Lv: Data
|     |     |     |     | curation (supporting); | Investigation | (supporting); | Methodology |     |
| --- | --- | --- | --- | ---------------------- | ------------- | ------------- | ----------- | --- |
ingtheelasticandthermalexpansionpropertiesofthematerial.This
(supporting);Resources(supporting);Software(supporting);Super-
simplifiedmodelisshowntobewidelyapplicablewithsmallerrors
vision(supporting);Writing–review&editing(supporting).David
| for measurement | with relatively  | thin metal              | coating in a vacuum. |                 |                   |                     |                        |          |
| --------------- | ---------------- | ----------------------- | -------------------- | --------------- | ----------------- | ------------------- | ---------------------- | -------- |
|                 |                  |                         |                      | G. Cahill:      | Conceptualization | (lead); Data        | curation (supporting); |          |
| We also         | derived the full | model that incorporates | the anisotropic      |                 |                   |                     |                        |          |
|                 |                  |                         |                      | Formal analysis | (supporting);     | Funding acquisition | (lead);                | Investi- |
elasticconstantsandthermalexpansioncoefficientofthematerial
that is under investigation. We established two unique features of gation (supporting); Methodology (equal); Project administration
thismethodascomparedwithFDTR:(1)alargersignalindepen- (lead);Resources(lead);Software(supporting);Supervision(lead);
dentofthetypeofmetalcoatingandlaserwavelength;(2)reduced Validation(supporting);Writing–review&editing(equal).
uncertaintypropagatedfrompumpandprobebeamradiiifusing
arelativelylargebeamoffset.Finally,wevalidatedthismethodby
DATAAVAILABILITY
| matching | the measured signal | and model prediction | and evaluat- |     |     |     |     |     |
| -------- | ------------------- | -------------------- | ------------ | --- | --- | --- | --- | --- |
ingtheagreementofmeasuredthermalconductivitieswithaccepted The data that support the findings of this study are available
valuesintherangeof0.1–300W/(mK). fromthecorrespondingauthoruponreasonablerequest.
| SUPPLEMENTARYMATERIAL |     |     |     | REFERENCES |     |     |     |     |
| --------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- |
Seethesupplementarymaterialforcalculationsanddiscussion 1W.S.CapinskiandH.J.Maris,Rev.Sci.Instrum.67,2720(1996).
areincludedconcerning:errorofisotropicfreethermalexpansion 2D.G.Cahill,Rev.Sci.Instrum.75,5119(2004).
modelasafunctionofmaterialsproperties;sensitivityanduncer- 3K.Kang,Y.K.Koh,C.Chiritescu,X.Zheng,andD.G.Cahill,Rev.Sci.Instrum.
| taintyanalysisofFDTR;comparisonwithpreviousFD-PBDmethod |     |     |     | 79,114901(2008). |     |     |     |     |
| ------------------------------------------------------- | --- | --- | --- | ---------------- | --- | --- | --- | --- |
intermsofsensitivity;andsimultaneousextractionoftwothermal 4Y.K.Koh,S.L.Singer,W.Kim,J.M.O.Zide,H.Lu,D.G.Cahill,A.Majumdar,
propertiesbycombiningFDTR. andA.C.Gossard,J.Appl.Phys.105,054303(2009).
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-12
PublishedunderanexclusivelicensebyAIPPublishing

Review of
ARTICLE scitation.org/journal/rsi
| Scientific Instruments |     |     |     |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- |
5A.J.Schmidt,R.Cheaito,andM.Chiesa,Rev.Sci.Instrum.80,094901(2009). 24J.Opsal,A.Rosencwaig,andD.L.Willenborg,Appl.Opt.22,3169(1983).
6J.P.FeserandD.G.Cahill,Rev.Sci.Instrum.83,104901(2012). 25G.Lv,E.Jensen,C.Shen,K.Yang,C.M.Evans,andD.G.Cahill,ACSAppl.
| 7Z.            |           |                  |                        | Polym.Mater.3,259(2020). |     |     |     |
| -------------- | --------- | ---------------- | ---------------------- | ------------------------ | --- | --- | --- |
| Guo, A. Verma, | X. Wu, F. | Sun, A. Hickman, | T. Masui, A. Kuramata, |                          |     |     |     |
M.Higashiwaki,D.Jena,andT.Luo,Appl.Phys.Lett.106,111909(2015). 26J.Shin,J.Sung,M.Kang,X.Xie,B.Lee,K.M.Lee,T.J.White,C.Leal,N.R.
8V.V.Medvedev,J.Yang,A.J.Schmidt,A.E.Yakshin,R.W.E.vandeKruijs, Sottos,P.V.Braun,andD.G.Cahill,Proc.Natl.Acad.Sci.U.S.A.116,5973
| E.Zoethout,andF.Bijkerk,J.Appl.Phys.118,085101(2015). |     |     |     | (2019). |     |     |     |
| ----------------------------------------------------- | --- | --- | --- | ------- | --- | --- | --- |
27X.Zheng,D.G.Cahill,R.Weaver,andJ.-C.Zhao,J.Appl.Phys.104,073509
9X.Qian,P.Jiang,andR.Yang,Mater.TodayPhys.3,70(2017).
| 10P.Jiang,X.Qian,X.Gu,andR.Yang,Adv.Mater.29,1701068(2017). |     |     |     | (2008). |     |     |     |
| ----------------------------------------------------------- | --- | --- | --- | ------- | --- | --- | --- |
28X.Xie,X.Zheng,R.Weaver,J.-C.Zhao,andD.G.Cahill,J.Appl.Phys.122,
11P.Jiang,X.Qian,andR.Yang,Rev.Sci.Instrum.88,074901(2017).
219901(2017).
12M.Li,J.S.Kang,andY.Hu,Rev.Sci.Instrum.89,084901(2018).
29J.B.SpicerandJ.W.Wagner,Acousto-OpticsandAcousticMicroscopy140,
13S.Huxtable,D.G.Cahill,V.Fauconnier,J.O.White,andJ.-C.Zhao,Nat.Mater.
163(1992).
3,298(2004).
30M.V.LubardaandV.A.Lubarda,IntermediateSolidMechanics(Cambridge
14E.López-Honorato,C.Chiritescu,P.Xiao,D.G.Cahill,G.Marsh,andT.J.
UniversityPress,2020).
Abram,J.Nucl.Mater.378,35(2008).
31A.J.Schmidt,X.Chen,andG.Chen,Rev.Sci.Instrum.79,114902(2008).
| 15J. Yang, C. Maragliano, | and A. | J. Schmidt, Rev. | Sci. Instrum. 84, 104904 |                             |              |                         |         |
| ------------------------- | ------ | ---------------- | ------------------------ | --------------------------- | ------------ | ----------------------- | ------- |
|                           |        |                  |                          | 32X. Zheng, High-Throughput | Measurements | of Thermal Conductivity | and the |
(2013).
CoefficientofThermalExpansion(UniversityofIllinoisatUrbana-Champaign,
| 16A.Sood,R.Cheaito,T.Bai,H.Kwon,Y.Wang,C.Li,L.Yates,T.Bougher, |     |     |     | 2008). |     |     |     |
| -------------------------------------------------------------- | --- | --- | --- | ------ | --- | --- | --- |
S.Graham,andM.Asheghi,NanoLett.18,3466(2018). 33T. C. Ting and T. C. Ting, Anisotropic Elasticity: Theory and Applications
17Z.Cheng,R.Cheaito,T.Bai,L.Yates,A.Sood,B.M.Foley,T.L.Bougher, (OxfordUniversityPressonDemand,1996).
F.Faili,M.Asheghi,andK.E.Goodson,InternationalHeatTransferConference 34H.Al-QahtaniandS.K.Datta,J.Appl.Phys.96,3645(2004).
DigitalLibrary(BegelHouse,Inc.,2018). 35Z.Zhang,P.Zhao,P.Lin,andF.Sun,Polymer47,4893(2006).
18J.-C.Zhao,X.Zheng,andD.G.Cahill,Scr.Mater.66,935(2012).
36L.C.K.CarwileandH.J.Hoge,“Thermalconductivityofpolystyrene:Selected
19X.Ji,Z.Cheng,E.K.Pek,andD.G.Cahill,J.Am.Ceram.Soc.104,4773
values,”PioneeringResearchDivision,U.S.ArmyNatickLaboratories:Natick,
| (2021). |     |     |     | MA(1966). |     |     |     |
| ------- | --- | --- | --- | --------- | --- | --- | --- |
20R.B.Wilson,B.A.Apgar,L.W.Martin,andD.G.Cahill,Opt.Express20, 37Y.Suemune,J.Phys.Soc.Jpn.20,174(1965).
| 28829(2012). |     |     |     | 38D.deLignyandP.Richet,Phys.Rev.B53,3013(1996). |     |     |     |
| ------------ | --- | --- | --- | ----------------------------------------------- | --- | --- | --- |
21J.Liu,G.-M.Choi,andD.G.Cahill,J.Appl.Phys.116,233107(2014). 39C.K.GanandY.Y.F.Liu,Phys.Rev.B94,134303(2016).
22P.Jiang,X.Qian,andR.Yang,J.Appl.Phys.124,161103(2018). 40W.M.Haynes,D.R.Lide,andT.J.Bruno,CRCHandbookofChemistryand
23J.Yang,E.Ziade,andA.J.Schmidt,Rev.Sci.Instrum.87,014901(2016).
Physics(CRCPress,2016).
Rev.Sci.Instrum.94,014903(2023);doi:10.1063/5.0126717 94,014903-13
PublishedunderanexclusivelicensebyAIPPublishing