# -*- coding: utf-8 -*-
"""Společné pomocné funkce pro vzorová řešení (render PNG, export).

VZOROVÉ ŘEŠENÍ PRO KONTROLU – NEPOUŽÍVAT DO PORTFOLIA.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import cadquery as cq

VYSTUPY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vystupy")
os.makedirs(VYSTUPY, exist_ok=True)

STITEK = "Vzorové řešení – ne do portfolia"
HUSTOTA_OCEL = 7.85e-3  # g/mm³ (7,85 g/cm³)


def cesta(nazev):
    return os.path.join(VYSTUPY, nazev)


def _trojuhelniky(tvar, tol=0.2):
    if isinstance(tvar, cq.Workplane):
        tvar = tvar.val()
    v, t = tvar.tessellate(tol, 0.3)
    v = np.array([(p.x, p.y, p.z) for p in v])
    return v[np.array(t)]


def render(dily, soubor, titulek, pohled=(25, -60), velikost=(10, 7)):
    """dily = seznam (tvar, barva). Uloží PNG se štítkem."""
    fig = plt.figure(figsize=velikost, dpi=110)
    ax = fig.add_subplot(111, projection="3d")
    svetlo = np.array([0.4, -0.6, 0.7]); svetlo /= np.linalg.norm(svetlo)
    vse = []
    for tvar, barva in dily:
        tri = _trojuhelniky(tvar)
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
        jas = 0.35 + 0.65 * np.abs(n @ svetlo)
        zakl = np.array(matplotlib.colors.to_rgb(barva))
        barvy = np.clip(zakl[None, :] * jas[:, None], 0, 1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=barvy, edgecolors="none"))
        vse.append(tri.reshape(-1, 3))
    vse = np.vstack(vse)
    lo, hi = vse.min(0), vse.max(0)
    stred, r = (lo + hi) / 2, (hi - lo).max() / 2
    for f, c in zip((ax.set_xlim, ax.set_ylim, ax.set_zlim), stred):
        f(c - r, c + r)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(*pohled)
    ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    fig.suptitle(titulek, fontsize=12)
    fig.text(0.5, 0.03, STITEK, ha="center", fontsize=14, color="red", weight="bold")
    fig.text(0.5, 0.5, STITEK, ha="center", va="center", fontsize=26, color="red",
             alpha=0.12, rotation=25, weight="bold")
    fig.savefig(cesta(soubor), bbox_inches="tight")
    plt.close(fig)


def objem(tvar):
    if isinstance(tvar, cq.Workplane):
        tvar = tvar.val()
    return tvar.Volume()
