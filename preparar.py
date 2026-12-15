#!/usr/bin/env python3
"""Preparar Calandria: convierte el codigo de NewPipe (TeamNewPipe/NewPipe) en Calandria.

Uso: python3 preparar.py <carpeta del codigo>
Si el codigo original cambio y algo no se encuentra, falla diciendo que.
"""
import pathlib
import re
import sys

APP_ID = "gonzalo.calandria"
NOMBRE = "Calandria"

# Colores del tema Calandria (naranja de la calandria, negro del antifaz, cielo claro)
NARANJA = "#E07A12"
NARANJA_OSCURO = "#9E4F08"
NARANJA_CLARO = "#F6A04D"
CIELO = "#CDEBF7"
NOCHE = "#13263F"

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
res = raiz / "app/src/main/res"


def falla(msg):
    print(f"::error::preparar.py (Calandria): {msg}")
    sys.exit(1)


def leer(rel):
    ruta = raiz / rel
    if not ruta.exists():
        falla(f"no existe {rel}")
    return ruta, ruta.read_text(encoding="utf-8")


def cambiar(rel, viejo_regex, nuevo, minimo=1, desc=""):
    ruta, t = leer(rel)
    t2, n = re.subn(viejo_regex, nuevo, t)
    if n < minimo:
        falla(f"no encontre {desc or viejo_regex} en {rel} ({n} de {minimo})")
    ruta.write_text(t2, encoding="utf-8")
    return n


def escribir(rel, texto):
    ruta = raiz / rel
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")


# 1. ID y nombre de la app (el namespace se queda en org.schabi.newpipe)
cambiar("app/build.gradle.kts", r"applicationId = NEWPIPE_APPLICATION_ID_OLD",
        f'applicationId = "{APP_ID}"', desc="applicationId")
cambiar("app/build.gradle.kts", r'resValue\("string", "app_name", "NewPipe"\)',
        f'resValue("string", "app_name", "{NOMBRE}")', desc="app_name")
print(f"[1] ID = {APP_ID}, nombre = {NOMBRE}")

# 2. Textos: "NewPipe" -> "Calandria" en todos los idiomas, menos los que hablan
#    del proyecto NewPipe real (donaciones, sitio web, licencia, privacidad, actualizaciones...)
DEJAR = ("donation", "website", "privacy_policy", "app_license", "update",
         "import_settings_vulnerable", "migration_info", "kao_dialog", "api23")
bloque = re.compile(r'(<string name="([^"]+)"[^>]*>)(.*?)(</string>)', re.S)


def cambiar_textos(m):
    if any(k in m.group(2) for k in DEJAR):
        return m.group(0)
    return m.group(1) + m.group(3).replace("NewPipe", NOMBRE) + m.group(4)


total = 0
base = 0
for f in sorted(res.glob("values*/strings.xml")):
    t = f.read_text(encoding="utf-8")
    t2 = bloque.sub(cambiar_textos, t)
    if t2 != t:
        n = t.count("NewPipe") - t2.count("NewPipe")
        total += n
        if f.parent.name == "values":
            base = n
        f.write_text(t2, encoding="utf-8")
if base < 10:
    falla(f"solo cambie {base} textos en values/strings.xml (esperaba 10 o mas)")
print(f"[2] {total} textos cambiados a {NOMBRE} ({base} en ingles)")

# 3. Icono: calandria cantando en una rama, con boton de reproducir, sobre cielo claro
FRENTE = """<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="150" android:viewportHeight="150">
    <group android:pivotX="75" android:pivotY="75" android:scaleX="0.57" android:scaleY="0.57">
        <path android:fillColor="#6B4423" android:pathData="M8 114 Q75 102 142 116 L142 123 Q75 110 8 121 Z"/>
        <path android:fillColor="#111111" android:pathData="M32 90 L6 110 L14 117 L42 98 Z"/>
        <group android:rotation="-15" android:pivotX="64" android:pivotY="88">
            <path android:fillColor="#F28A1E" android:pathData="M30 88a34 23 0 1 0 68 0a34 23 0 1 0 -68 0Z"/>
        </group>
        <path android:fillColor="#111111" android:pathData="M44 80 C60 72 82 76 92 88 C78 98 58 100 40 92 Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M54 85 C64 81 76 83 83 87 L81 90 C72 87 62 87 55 89 Z"/>
        <path android:fillColor="#F28A1E" android:pathData="M76 60a20 20 0 1 0 40 0a20 20 0 1 0 -40 0Z"/>
        <path android:fillColor="#111111" android:pathData="M91 78a10 12 0 1 0 20 0a10 12 0 1 0 -20 0Z"/>
        <path android:fillColor="#111111" android:pathData="M88 55 L113 56 L112 65 L96 69 Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M98.4 59a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0 -5.2 0Z"/>
        <path android:fillColor="#4A4A52" android:pathData="M112 56 L135 54 L112 61 Z"/>
        <path android:fillColor="#4A4A52" android:pathData="M112 63 L132 70 L111 66 Z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M115 38a5 4 0 1 0 10 0a5 4 0 1 0 -10 0Z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M123.5 20h2v18h-2z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M132 30a5 4 0 1 0 10 0a5 4 0 1 0 -10 0Z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M140.5 12h2v18h-2z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M123.5 18h19v3h-19z"/>
        <path android:fillColor="#1B2A4A" android:pathData="M99 118a13 13 0 1 0 26 0a13 13 0 1 0 -26 0Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M107.5 111.5 L119 118 L107.5 124.5 Z"/>
    </group>
</vector>
"""
MONO = """<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="150" android:viewportHeight="150">
    <group android:pivotX="75" android:pivotY="75" android:scaleX="0.57" android:scaleY="0.57">
        <path android:fillColor="#FFFFFF" android:pathData="M8 114 Q75 102 142 116 L142 123 Q75 110 8 121 Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M32 90 L6 110 L14 117 L42 98 Z"/>
        <group android:rotation="-15" android:pivotX="64" android:pivotY="88">
            <path android:fillColor="#FFFFFF" android:pathData="M30 88a34 23 0 1 0 68 0a34 23 0 1 0 -68 0Z"/>
        </group>
        <path android:fillColor="#FFFFFF" android:pathData="M44 80 C60 72 82 76 92 88 C78 98 58 100 40 92 Z"/>
        <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M76 60a20 20 0 1 0 40 0a20 20 0 1 0 -40 0ZM97.8 59a3.2 3.2 0 1 0 6.4 0a3.2 3.2 0 1 0 -6.4 0Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M91 78a10 12 0 1 0 20 0a10 12 0 1 0 -20 0Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M112 56 L135 54 L112 61 Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M112 63 L132 70 L111 66 Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M115 38a5 4 0 1 0 10 0a5 4 0 1 0 -10 0Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M123.5 20h2v18h-2z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M132 30a5 4 0 1 0 10 0a5 4 0 1 0 -10 0Z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M140.5 12h2v18h-2z"/>
        <path android:fillColor="#FFFFFF" android:pathData="M123.5 18h19v3h-19z"/>
        <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M99 118a13 13 0 1 0 26 0a13 13 0 1 0 -26 0ZM107.5 111.5 L119 118 L107.5 124.5 Z"/>
    </group>
</vector>
"""
FONDO = f"""<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="150" android:viewportHeight="150">
    <path android:fillColor="{CIELO}" android:pathData="M0 0h150v150H0z"/>
</vector>
"""
ICONO = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/calandria_fondo" />
    <foreground android:drawable="@drawable/calandria_frente" />
    <monochrome android:drawable="@drawable/calandria_mono" />
</adaptive-icon>
"""
leer("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml")
escribir("app/src/main/res/drawable/calandria_frente.xml", FRENTE)
escribir("app/src/main/res/drawable/calandria_mono.xml", MONO)
escribir("app/src/main/res/drawable/calandria_fondo.xml", FONDO)
escribir("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml", ICONO)
print("[3] icono de calandria listo")

# 4. Icono de notificaciones: silueta de la calandria (reemplaza el triangulo de NewPipe)
pngs = list(res.glob("drawable-*/ic_newpipe_triangle_white.png"))
if not pngs:
    falla("no encontre los PNG de ic_newpipe_triangle_white")
for p in pngs:
    p.unlink()
NOTIF = (MONO.replace('android:width="108dp" android:height="108dp"',
                      'android:width="24dp" android:height="24dp"')
         .replace('android:scaleX="0.57" android:scaleY="0.57"',
                  'android:scaleX="1" android:scaleY="1"'))
if 'android:width="24dp"' not in NOTIF or 'android:scaleX="1"' not in NOTIF:
    falla("no pude armar el icono de notificaciones")
escribir("app/src/main/res/drawable/ic_newpipe_triangle_white.xml", NOTIF)
print(f"[4] icono de notificaciones ({len(pngs)} PNG reemplazados)")

# 5. Pantalla de inicio (splash): la calandria sobre cielo (claro) o azul noche (oscuro)
for carpeta, color in (("drawable", CIELO), ("drawable-night", NOCHE)):
    leer(f"app/src/main/res/{carpeta}/splash_background.xml")
    escribir(f"app/src/main/res/{carpeta}/splash_background.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <color android:color="{color}" />
    </item>
    <item android:drawable="@drawable/calandria_frente" android:gravity="center"
        android:width="288dp" android:height="288dp" />
</layer-list>
""")
print("[5] pantalla de inicio")

# 6. Tema Calandria: el rojo de YouTube pasa a naranja calandria (solo colores)
rel = "app/src/main/res/values/colors_services.xml"
cambiar(rel, r'(<color name="light_youtube_primary_color">)[^<]*(</color>)',
        lambda m: m.group(1) + NARANJA + m.group(2), desc="light_youtube_primary_color")
cambiar(rel, r'(<color name="dark_youtube_primary_color">)[^<]*(</color>)',
        lambda m: m.group(1) + NARANJA_OSCURO + m.group(2), desc="dark_youtube_primary_color")
rel = "app/src/main/res/values/colors.xml"
cambiar(rel, r'(<color name="light_settings_accent_color">)[^<]*(</color>)',
        lambda m: m.group(1) + NARANJA + m.group(2), desc="light_settings_accent_color")
cambiar(rel, r'(<color name="dark_settings_accent_color">)[^<]*(</color>)',
        lambda m: m.group(1) + NARANJA_CLARO + m.group(2), desc="dark_settings_accent_color")
cambiar(rel, r'(<color name="ic_launcher_background">)[^<]*(</color>)',
        lambda m: m.group(1) + NARANJA + m.group(2), desc="ic_launcher_background")
print("[6] tema Calandria (naranja)")

print("Listo: codigo preparado para Calandria")
