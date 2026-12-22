# Texturas del servidor

Paquete combinado de texturas para el servidor (Paper 1.20.6).

## Contenido actual
- BetterModel y MythicMobs. Incluye los 165 modelos de BetterModel renovados. Mascotas utiliza 20 de ellos, siete compartidos con MythicMobs. Conserva la asignación de las 1559 piezas al reconstruir el paquete.
- Slimefun + addons (Slimefun-Resourcepack de xMikux, v1.9.0; créditos en pack.mcmeta)
- To Infinity de Racingsky (solo objetos de Slimefun que xMikux no cubre)
- UltimateFood
- CombatWeaponryPlus 1.5.7
- QualityArmory (arriba)
- Texturas propias del servidor (namespace `servidor`, números desde 6000001): Arsenal, Sabor, Oficios, Bajomundo, Ciudad, Mascotas, Psique, Casino y los addons sin paquete público (Cultivation, CompressionCraft, FoxyMachines, Netheopoiesis, DynaTech, Networks, etc.). Generadas con `herramientas/sprites/`.

- Arcos y ballestas propios con animación de tensado (y virote/cohete cargado en ballestas).
- Capa `servidor_1_21_4` para clientes 1.21.4 o más nuevos (ViaVersion): mismas texturas con el formato nuevo `items/`.

- Retoques de ChatGPT sobre los dibujos propios (más detalle y objetos ambiguos corregidos). En la herramienta van en la carpeta `retoques/` y siempre ganan sobre lo generado.

## Uso en el servidor
1. `item-models.yml` va en `plugins/Slimefun/item-models.yml` (reemplaza el de 0s).
2. En `plugins/CWPFix/config.yml`:
   ```yaml
   paquete-unico:
     url: "https://raw.githubusercontent.com/DaiGeass/Textures/main/Texturas.zip"
     sha1: "0f538d0cecff4fcd15684f3af0547a4f8796ed8b"
   ```
3. Reiniciar el servidor.

Cada vez que cambie `Texturas.zip` cambia su sha1: hay que actualizarlo en la config.

## Reconstruir
`python3 herramientas/merge.py Texturas.zip slimefun.zip ultimatefood.zip cwp.zip qualityarmory.zip`
(el primero queda abajo, el último arriba; los modelos de objeto se fusionan).
Después: `python3 herramientas/overlay_1214.py Texturas.zip slimefun.zip` para la capa de clientes nuevos.
