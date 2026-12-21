# Texturas del servidor

Paquete combinado de texturas para el servidor (Paper 1.20.6).

## Contenido actual
- Slimefun + addons (Slimefun-Resourcepack de xMikux, v1.9.0; créditos en pack.mcmeta)
- To Infinity de Racingsky (solo objetos de Slimefun que xMikux no cubre)
- UltimateFood
- CombatWeaponryPlus 1.5.7
- QualityArmory (arriba)
- Pendiente: texturas propias (Arsenal, Sabor, Ciudad, etc.)

## Uso en el servidor
1. `item-models.yml` va en `plugins/Slimefun/item-models.yml` (reemplaza el de 0s).
2. En `plugins/CWPFix/config.yml`:
   ```yaml
   paquete-unico:
     url: "https://raw.githubusercontent.com/DaiGeass/Textures/main/Texturas.zip"
     sha1: "aa730e2c87daba289bc193184b98af375585103a"
   ```
3. Reiniciar el servidor.

Cada vez que cambie `Texturas.zip` cambia su sha1: hay que actualizarlo en la config.

## Reconstruir
`python3 herramientas/merge.py Texturas.zip slimefun.zip ultimatefood.zip cwp.zip qualityarmory.zip`
(el primero queda abajo, el último arriba; los modelos de objeto se fusionan).
