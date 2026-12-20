# Chapitre 7 – Figures 7.1 à 7.20

from pathlib import Path
from tempfile import NamedTemporaryFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator, LogLocator
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from ch7_algorithmes import (
    euler_explicite, rk2_heun, rk4, euler_implicite,
    f_ordre, y_exacte,
)

DOSSIER = Path(__file__).resolve().parents[2] / "Figures"
DOSSIER.mkdir(exist_ok=True)
# Pour une épaisseur de 0,76 point après réduction par pdfLaTeX.
TRAIT_MIN = round(0.76 / 0.60916, 6)
plt.rcParams.update({
    "axes.linewidth": TRAIT_MIN, "grid.linewidth": TRAIT_MIN,
    "xtick.major.width": TRAIT_MIN, "ytick.major.width": TRAIT_MIN,
    "xtick.minor.width": TRAIT_MIN, "ytick.minor.width": TRAIT_MIN,
    "lines.markeredgewidth": TRAIT_MIN,
    "font.family": "DejaVu Sans", "font.size": 12.5,
    "axes.labelsize": 12.5, "xtick.labelsize": 12.5,
    "ytick.labelsize": 12.5, "legend.fontsize": 12.5,
    "axes.spines.top": True, "axes.spines.right": True,
    "grid.alpha": 0.22, "lines.linewidth": 1.15,
    "pdf.fonttype": 42, "mathtext.fontset": "dejavusans",
    "legend.borderpad": 0.35, "legend.labelspacing": 0.28,
    "legend.handlelength": 2.2, "legend.handletextpad": 0.55,
    "legend.framealpha": 1.0, "legend.fancybox": False,
})
virgule = FuncFormatter(lambda x, pos: f"{x:g}".replace(".", ","))
STYLES = [
    dict(color="black", ls="-", lw=1.15, marker="o", mfc="black", ms=3.8),
    dict(color="black", ls="--", lw=1.5, marker="s", mfc="white", ms=3.8),
    dict(color="black", ls="-.", lw=1.7, marker="^", mfc="white", ms=4.0),
]
IMPLICITES = [
    dict(color="black", ls="--", lw=1.5, marker="D", mfc="white", ms=4.0),
    dict(color="black", ls="-.", lw=1.7, marker="v", mfc="white", ms=4.0),
]


def figure(xlabel, ylabel, logx=False, logy=False):
    fig, ax = plt.subplots(figsize=(5.75, 3.55))
    fig.subplots_adjust(left=0.205, right=0.975, bottom=0.225, top=0.96)
    ax.set_xlabel(xlabel, labelpad=3)
    ax.set_ylabel(ylabel, labelpad=5)
    if logx:
        ax.set_xscale("log")
    else:
        ax.xaxis.set_major_formatter(virgule)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
    if logy:
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(LogLocator(numticks=7))
    else:
        ax.yaxis.set_major_formatter(virgule)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.grid(True, which="major")
    return fig, ax


def preparer_traits(fig):
    """Renforcer les traits fins sans modifier la cadence des tirets."""
    motifs = {"--": "dashed", ":": "dotted", "-.": "dashdot"}
    for axe in fig.axes:
        lignes = list(axe.lines)
        legende = axe.get_legend()
        if legende is not None:
            legende.get_frame().set_linewidth(TRAIT_MIN)
            lignes.extend(legende.get_lines())
        for ligne in lignes:
            largeur = ligne.get_linewidth()
            if 0 < largeur < TRAIT_MIN:
                ligne.set_linewidth(TRAIT_MIN)
                if ligne.is_dashed():
                    style = motifs[ligne.get_linestyle()]
                    motif = plt.rcParams[f"lines.{style}_pattern"]
                    ligne.set_dashes([x * largeur / TRAIT_MIN for x in motif])


def enregistrer(fig, nom, titre):
    preparer_traits(fig)
    with NamedTemporaryFile(dir=DOSSIER, suffix=".pdf", delete=False) as fichier:
        provisoire = Path(fichier.name)
        try:
            fig.savefig(fichier, format="pdf", metadata={
                "Title": titre, "Author": "Saber EL AREM", "Creator": "Matplotlib",
                "CreationDate": None, "ModDate": None,
            })
        except BaseException:
            provisoire.unlink(missing_ok=True)
            raise
        finally:
            plt.close(fig)
    provisoire.replace(DOSSIER / f"{nom}.pdf")


def reference(ax, t, y):
    ax.plot(t, y, color="0.4", lw=1.2, label="Solution exacte")


def legende_au_dessus(fig, ax, ordre=None):
    """Garder la légende hors des courbes et des repères de franchissement."""
    lignes, noms = ax.get_legend_handles_labels()
    if ordre is None:
        ordre = range(len(lignes))
    fig.subplots_adjust(top=0.78 if len(lignes) <= 4 else 0.71)
    # À la largeur imprimée de 252 points, 1,3 point devient 0,79 point.
    for bord in ax.spines.values():
        bord.set_linewidth(1.3)
    ax.tick_params(width=1.3)
    for ligne in lignes:
        ligne.set_linewidth(max(ligne.get_linewidth(), 1.3))
    ax.legend([lignes[i] for i in ordre], [noms[i] for i in ordre],
              loc="upper center", bbox_to_anchor=(0.57, 0.98),
              bbox_transform=fig.transFigure, borderaxespad=0,
              ncol=2, handlelength=1.75, columnspacing=0.8)


def grille(T, N):
    return np.linspace(0.0, T, int(N)+1)


def oscillateur(t, y, omega):
    return np.array([y[1], -omega**2*y[0]])


def energie(y, omega):
    return (y[:, 1]**2 + (omega*y[:, 0])**2)/2


# Décroissance explicite : mêmes pas et mêmes valeurs finales que dans le cours.
fig, ax = figure("Temps $t$ (s)", "Valeur $y$ (sans dimension)")
tref = np.linspace(0, .1, 1001)
reference(ax, tref, np.exp(-100*tref))
for (h, style) in zip([.025, .020, .005], STYLES):
    t = grille(.1, round(.1/h))
    y = euler_explicite(lambda t, y, p: -100*y, t, 1.0)
    ax.plot(t, y, **style, label=f"Euler, h = {h:g} s".replace(".", ","))
fig.subplots_adjust(top=0.78)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.02), borderaxespad=0,
          ncol=2, handlelength=1.6, columnspacing=0.7)
enregistrer(fig, "ch7_explicit_decay_trajectories", "Euler : trajectoires dissipatives")

# Les nombres de pas sont ceux des courbes de cette édition.
Ns = np.array([2,3,4,5,6,7,8,10,11,13,15,18,20,24,28,32,37,43,50,58,
               67,78,91,105,122,141,163,189,219,254,294,341,395,457,
               530,614,711,823,954,1105,1280])
hs = .1/Ns
fig, ax = figure("Pas $h$ (s)", "Erreur absolue à $T$ = 0,1 s", True, True)
for methode, style, nom in zip([euler_explicite,rk2_heun,rk4], STYLES,
                               ["Euler explicite","RK2-Heun","RK4"]):
    err = [abs(methode(lambda t,y,p: -100*y,grille(.1,N),1.)[-1]
               -np.exp(-10)) for N in Ns]
    ax.plot(hs, err, **style, markevery=4, label=nom)
ax.axvline(.02, color="0.4", ls=":", lw=.9)
ax.text(.0185, 2e-10, "$h$ = 0,02", rotation=90, ha="right", va="bottom")
ax.legend(loc="upper left")
enregistrer(fig, "ch7_explicit_decay_errors", "Euler, Heun et RK4 : erreur dissipative")

omega, T, h = 20.0, 2.0, .005
t = grille(T, round(T/h))
trajectoires = [m(oscillateur,t,np.array([1.,0.]),omega)
               for m in [euler_explicite,rk2_heun,rk4]]
fig, ax = figure("Temps $t$ (s)", "Déplacement $u$ (m)")
reference(ax,t,np.cos(omega*t))
# Les trois séries de marqueurs occupent des nœuds distincts du même maillage.
for y, style, nom, debut in zip(trajectoires, STYLES,
                               ["Euler explicite", "RK2-Heun", "RK4"], [0, 8, 24]):
    ax.plot(t, y[:, 0], **style, markevery=(debut, 32), label=nom)
legende_au_dessus(fig, ax)
enregistrer(fig,"ch7_explicit_oscillator_u","Oscillateur : déplacement, omega=20 et h=0,005")

fig,ax=figure("Temps $t$ (s)",r"$|E_n/E_0-1|$ (sans dimension)",logy=True)
for y,style,nom in zip(trajectoires,STYLES,
                      ["Euler (croissance)","Heun (croissance)","RK4 (décroissance)"]):
    E=energie(y,omega);d=abs(E/E[0]-1);ok=d>0
    ax.plot(t[ok],d[ok],**style,markevery=40,label=nom)
fig.subplots_adjust(top=0.70)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.03), borderaxespad=0)
enregistrer(fig,"ch7_explicit_oscillator_energy","Oscillateur : écart relatif d'énergie")

# Euler implicite et Crank–Nicolson : résolution algébrique du même mode.
fig,ax=figure("Temps $t$ (s)","Valeur $y$ (sans dimension)")
t=grille(.5,10);tref=np.linspace(0,.5,1001)
reference(ax,tref,np.exp(-200*tref))
for R,style,nom in zip([1/(1+10),(1-5)/(1+5)],IMPLICITES,
                       ["Euler implicite","Crank–Nicolson"]):
    ax.plot(t,R**np.arange(len(t)),**style,label=nom)
ax.axhline(0,color="0.55",ls=":",lw=.7)
ax.legend(loc="upper right")
enregistrer(fig,"ch7_implicit_stiff_trajectories","Mode rapide : Euler implicite et Crank–Nicolson")

Ns=np.array([2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,20,22,24,27,29,32,
             36,39,43,48,53,58,64,71,78,86,94,104,115,126,139,153,169,
             186,205,226,249,274,302,333,366,404,444,490,539,594,654,
             720,793,874,963,1060,1168,1286,1416,1560,1718,1892,2084,
             2295,2528,2784,3066,3376,3719,4096])
hs=.5/Ns;z=200*hs
fig,ax=figure("Pas $h$ (s)","Erreur absolue à $T$ = 0,5 s",True,True)
for R,style,nom in zip([1/(1+z),(1-z/2)/(1+z/2)],IMPLICITES,
                       ["Euler implicite","Crank–Nicolson"]):
    ax.plot(hs,abs(R**Ns-np.exp(-100)),**style,markevery=7,label=nom)
ax.legend(loc="upper left")
enregistrer(fig,"ch7_implicit_stiff_errors","Mode rapide : erreur finale des méthodes implicites")


def demarrage_rk4(a,y,h):
    k1=a*y;k2=a*(y+h*k1/2);k3=a*(y+h*k2/2);k4=a*(y+h*k3)
    return y+h*(k1+2*k2+2*k3+k4)/6


def multipas(a,T,N,nom):
    h=T/N;y=np.empty(N+1);y[0]=1
    y[1]=1/(1-h*a) if nom=="BDF2" else demarrage_rk4(a,1.,h)
    for n in range(1,N):
        if nom=="BDF2":y[n+1]=(4*y[n]-y[n-1])/(3-2*h*a)
        else:
            pred=y[n]+h*(3*a*y[n]-a*y[n-1])/2
            y[n+1]=pred if nom=="AB2" else y[n]+h*(a*y[n]+a*pred)/2
    return y


noms=["AB2","AB2-AM2, une correction","BDF2"]
fig,ax=figure("Temps $t$ (s)","Valeur $y$ (sans dimension)")
tref=np.linspace(0,.1,1001);reference(ax,tref,np.exp(-100*tref))
for nom,style in zip(noms,STYLES):
    ax.plot(grille(.1,4),multipas(-100.,.1,4,nom),**style,label=nom)
ax.legend(loc="lower left")
enregistrer(fig,"ch7_multistep_stiff_trajectories","Méthodes multipas sur un mode rapide")

Ns=np.array([4,5,6,7,9,10,11,13,15,17,20,23,26,30,35,40,46,53,60,69,
             79,91,105,120,137,158,181,207,237,272,312,357,409,469,538,
             616,706,809,928,1063,1218,1396,1600])
fig,ax=figure("Pas $h$ (s)","Erreur absolue à $T$ = 10 s",True,True)
for nom,style in zip(noms,STYLES):
    errors=[abs(multipas(-1.,10.,int(N),nom)[-1]-np.exp(-10)) for N in Ns]
    ax.plot(10/Ns,errors,**style,markevery=4,label=nom)
ax.legend(loc="upper left")
enregistrer(fig,"ch7_multistep_error_vs_h","Méthodes multipas : erreur en fonction du pas")

Ns=np.array([20,23,27,31,36,42,49,57,66,77,90,105,122,142,165,192,224,
             260,303,353,410,477,555,646,751,874,1016,1182,1375,1600])
fig,ax=figure("Évaluations de $f$ (amorçage inclus)","Erreur absolue à $T$ = 10 s",True,True)
for nom,style,cost in zip(noms[:2],STYLES[:2],[Ns+5,2*Ns+4]):
    errors=[abs(multipas(-1.,10.,int(N),nom)[-1]-np.exp(-10)) for N in Ns]
    ax.plot(cost,errors,**style,markevery=3,label=nom)
ax.legend(loc="upper right")
enregistrer(fig,"ch7_multistep_cost_error","Adams : coût et erreur finale")

# Échelles, croissance transitoire et événement.
t=grille(2.,20)
fig,ax=figure("Temps $t$ (s)","Erreur relative (sans dimension)")
for i,y0 in enumerate([1e-9,1e6]):
    y=euler_explicite(lambda t,y,p:-y,t,y0)
    ax.plot(t,abs(y-y0*np.exp(-t))/(y0*np.exp(-t)),**STYLES[i],
            markevery=(0 if i==0 else 1,3),
            label=r"Valeur initiale : $10^{-9}$" if i==0 else r"Valeur initiale : $10^{6}$")
ax.legend(loc="upper left")
enregistrer(fig,"ch7_quality_scaling","Échelles différentes : erreurs relatives")

fig,ax=figure("Temps $t$ (s)","Norme euclidienne de l'état")
A=np.array([[-1001.,1000.],[0.,-1.]])
tref=np.linspace(0,1,4001)
exact=np.column_stack((np.exp(-tref)-np.exp(-1001*tref),np.exp(-tref)))
reference(ax,tref,np.linalg.norm(exact,axis=1))
for h in [.001,.002]:
    t=grille(1.,round(1/h));y=euler_explicite(lambda t,y,p:A@y,t,np.array([0.,1.]))
    if h==.001:
        ax.plot(t,np.linalg.norm(y,axis=1),**STYLES[0],markevery=100,label="Euler, h = 0,001 s")
    else:
        ax.plot(t,np.linalg.norm(y,axis=1),ls="none",marker="s",ms=2.1,
                color="black",mfc="black",mew=0,label="Euler, h = 0,002 s (carrés)")
fig.subplots_adjust(top=0.70)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.02), borderaxespad=0, markerscale=1.7)
enregistrer(fig,"ch7_quality_stability","Croissance transitoire et instabilité numérique")

fig,ax=figure("Temps $t$ (s)","Valeur $y$ (sans dimension)")
t=np.r_[np.arange(0.,3.,.4),3.];y=euler_explicite(lambda t,y,p:1-y,t,0.)
tref=np.linspace(0,3,1001);reference(ax,tref,1-np.exp(-tref))
ax.plot(t,y,**STYLES[0],label="Euler et interpolant affine")
k=np.flatnonzero(y>=.8)[0]
te=t[k-1]+(t[k]-t[k-1])*(.8-y[k-1])/(y[k]-y[k-1])
ax.axhline(.8,color="0.45",ls=":",lw=1,label="Seuil : 0,8")
ax.axvline(np.log(5),color="0.35",ls="--",lw=1,label=f"Date exacte : {np.log(5):.3f} s".replace(".",","))
ax.axvline(te,color="black",ls=":",lw=1.3,label=f"Date interpolée : {te:.3f} s".replace(".",","))
legende_au_dessus(fig, ax, ordre=[1, 3, 4, 0, 2])
enregistrer(fig,"ch7_quality_event","Localisation d'un franchissement sur Euler")

fig,ax=figure("Début du pas interne $t_n$ (s)","Pas accepté $h_n$ (s)",logy=True)
for nom,style in zip(["RK45","BDF"],STYLES):
    sol=solve_ivp(lambda t,y:-100*y,(0.,2.),[1.],method=nom,rtol=1e-7,atol=1e-10)
    if not sol.success:raise RuntimeError(sol.message)
    ax.plot(sol.t[:-1],np.diff(sol.t),**style,markevery=max(1,(len(sol.t)-1)//12),label=nom)
ax.legend(loc="lower right")
enregistrer(fig,"ch7_solve_ivp_internal_steps","Pas internes de RK45 et BDF")

# Oscillateur amorti : paramètres et grille du listing du cours.
params=(1.,1.,100.);m,c,k=params;T=4*2*np.pi/10;t=grille(T,160)
def amorti(t,y,p):
    m,c,k=p;return np.array([y[1],-(c*y[1]+k*y[0])/m])
alpha=c/(2*m);beta=np.sqrt(k/m-alpha**2)
tref=np.linspace(0,T,1001)
u=np.exp(-alpha*tref)*(np.cos(beta*tref)+alpha/beta*np.sin(beta*tref))
v=-k/(m*beta)*np.exp(-alpha*tref)*np.sin(beta*tref)
fig,ax=figure("Temps $t$ (s)",r"Énergie $E_n/E_0$",logy=True)
reference(ax,tref,(m*v*v+k*u*u)/k)
for methode,style,nom in zip([euler_explicite,rk4,euler_implicite],
                            [STYLES[0],STYLES[2],IMPLICITES[0]],
                            ["Euler explicite","RK4","Euler implicite"]):
    y=methode(amorti,t,np.array([1.,0.]),params)
    E=(m*y[:,1]**2+k*y[:,0]**2)/2
    ax.plot(t,E/E[0],**style,markevery=16,label=nom)
ax.legend(loc="lower left")
enregistrer(fig,"ch7_case_oscillator_energy","Oscillateur amorti : énergie normalisée")

# Réseau thermique : intégration séparée à l'instant de commutation.
def thermique(t,y,P):
    T1,T2=y
    return np.array([-(T1-T2)/.01-(T1-293)+P,
                     ((T1-T2)/.01-(T2-293))/200])
fig,ax=figure("Temps $t$ (s)","Température (K)")
t1=np.linspace(0,5,101);t2=np.linspace(5,50,901)
for nom,marker in [("RK45","o"),("BDF","s")]:
    s1=solve_ivp(thermique,(0,5),[293.,293.],args=(0.,),method=nom,rtol=1e-6,atol=1e-9,dense_output=True)
    if not s1.success:raise RuntimeError(s1.message)
    s2=solve_ivp(thermique,(5,50),s1.y[:,-1],args=(200.,),method=nom,rtol=1e-6,atol=1e-9,dense_output=True)
    if not s2.success:raise RuntimeError(s2.message)
    tt=np.r_[t1,t2[1:]];yy=np.column_stack((s1.sol(t1),s2.sol(t2[1:])))
    for j,ls in enumerate(["-","--"]):
        ax.plot(tt,yy[j],color="black",ls=ls,lw=1.2,marker=marker,ms=3.8,
                mfc="black" if nom=="RK45" else "white",
                markevery=(50 if nom=="RK45" else 0,100),
                label=f"$T_{j+1}$, {nom}")
ax.axvline(5,color="0.5",ls=":",lw=.8)
ax.legend(loc="lower right",ncol=1)
enregistrer(fig,"ch7_case_thermal_stiff","Réseau thermique : températures RK45 et BDF")

fig,ax=figure("Temps $t$ (s)","Concentration $A$ (mol/L)")
t=grille(2,8);tref=np.linspace(0,2,1001);reference(ax,tref,np.exp(-5*tref))
ax.plot(t,(1-5*.25)**np.arange(9),**STYLES[0],label="Euler explicite")
ax.plot(t,(1+5*.25)**(-np.arange(9,dtype=float)),**IMPLICITES[0],label="Euler implicite")
ax.legend(loc="upper right")
enregistrer(fig,"ch7_case_reactor_positivity","Réacteur : positivité des concentrations")

p=np.array([2*np.pi,.10,.50,.30,.20,20.])
def couple(t,y,p):
    w,gamma,alpha,beta,delta,Tinf=p;u,v,T=y
    return np.array([v,-w*w*u-gamma*v+alpha*(T-Tinf),-beta*(T-Tinf)+delta*v*v])
sol=solve_ivp(couple,(0,10),[1.,0.,p[-1]],args=(p,),rtol=1e-9,
              atol=np.array([1e-9,1e-8,1e-7]),dense_output=True)
if not sol.success:raise RuntimeError(sol.message)
t=np.linspace(0,10,2001)
fig,ax=figure("Temps $t$ (s)",r"Excès de température $T-T_\infty$ (K)")
ax.plot(t,sol.sol(t)[2]-p[-1],color="black",lw=1.2)
enregistrer(fig,"ch7_case_coupled_temperature","Couplage mécanique-thermique : excès de température")

# Mission 7 : même modèle, même événement, mêmes tolérances que le listing.
C1,C2,G12,Ga,P,Tamb=100.,500.,10.,2.,80.,22.
def reseau(t,y):
    T1,T2=y
    return np.array([(P-G12*(T1-T2))/C1,(G12*(T1-T2)-Ga*(T2-Tamb))/C2])
def seuil(t,y):return y[1]-50
seuil.direction=1.;seuil.terminal=False
sol=solve_ivp(reseau,(0,1000),[Tamb,Tamb],method="BDF",rtol=1e-8,atol=1e-9,events=seuil,dense_output=True)
if not sol.success:raise RuntimeError(sol.message)
if sol.t_events[0].size!=1:raise RuntimeError("Un franchissement unique est attendu.")
t=np.linspace(0,1000,4001);yy=sol.sol(t);te=sol.t_events[0][0]
fig,ax=figure("Temps $t$ (s)","Température (°C)")
for j,style in enumerate(STYLES[:2]):ax.plot(t,yy[j],**style,markevery=(j*100+80,400),label=f"$T_{j+1}$")
ax.axhline(50,color="0.4",ls=":",lw=.9,label="Seuil sur $T_2$ : 50 °C")
ax.axvline(te,color="0.25",ls="-.",lw=.9,label=f"Franchissement : {te:.3f} s".replace(".",","))
ax.plot([te],[50],marker="s",mfc="white",mec="black",ms=5)
legende_au_dessus(fig, ax)
enregistrer(fig,"ch7_mission7_transient","Mission 7 : transitoire du réseau thermique")

# Exercices 7.1 et 7.3 : mêmes grilles de convergence et mêmes budgets.
fig,ax=figure("Pas $h$ (s)","Erreur absolue à $T$ = 5 s",True,True)
Ns=10*2**np.arange(7)
for methode,style,nom in zip([euler_explicite,rk2_heun,rk4],STYLES,["Euler explicite","RK2-Heun","RK4"]):
    errors=[abs(methode(f_ordre,grille(5,N),1.)[-1]-y_exacte(5)) for N in Ns]
    ax.plot(5/Ns,errors,**style,label=nom)
ax.legend(loc="lower right")
enregistrer(fig,"ch7_solution_order","Exercice 7.1 : ordres observés")

fig,ax=figure("Évaluations de $f$","Erreur absolue à $T$ = 5 s",True,True)
budgets=np.array([40,80,160,320,640])
for methode,style,nom,s in zip([euler_explicite,rk2_heun,rk4],STYLES,["Euler explicite","RK2-Heun","RK4"],[1,2,4]):
    errors=[abs(methode(f_ordre,grille(5,B//s),1.)[-1]-y_exacte(5)) for B in budgets]
    ax.plot(budgets,errors,**style,label=nom)
ax.legend(loc="lower left")
enregistrer(fig,"ch7_solution_cost_precision","Exercice 7.3 : coût et précision")
