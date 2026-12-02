# v002 静帧实际提示词

日期：2026-12-02。工具：内置 imagegen。参考图只限定所述职责；两张结果为独立候选，未覆盖 v001。

## BG03-RIDGE-STYLIZED-C001

输入参考：`assets/chatgpt-v001/BG03-LOESS-RIDGE-ROAD-C001.png`，约束构图与地理。

> Edit the referenced loess ridge landscape into a cinema-grade stylized animated-feature establishing frame, 16:9. Preserve the single winding dirt road from near foreground toward a small village on the far ridge, the rolling Loess Plateau geography, warm late-afternoon sun from frame left and the camera's broad three-quarter view. Rebuild the landforms as large, readable sculpted masses with a few intentional erosion lines, not thousands of tiny etched cracks. Replace noisy scattered grass and repeated golden specks with sparse, purposeful clumps only at the road edge; reduce background microtexture and let distant hills fall into atmospheric haze. Keep one clear main focal path and generous quiet shapes. Filmic texture: restrained clay-and-earth materials, layered warm ochre and cool violet shadows, subtle roughness, physically plausible light and soft volumetric atmosphere, natural depth. Rich, elegant 3D animated-film look suitable for a theatrical wide shot, high detail only in foreground focal areas. No people, no lettering, no collage, no toy-like miniature terrain, no oversharpening, no ornamental rock pattern. The referenced image is the composition/geography target, not a texture to paste over.

输出：`BG03-RIDGE-STYLIZED-C001.png`，SHA256 `97EA6C121834EBAAA38C02A264C40413EBAFFA92887B04061DA0E423EA2A5855`。

## CHV04-DRUM-TWO-SHOT-C001

输入参考：`assets/chatgpt-v001/KF-STORY04-DRUM-TROUPE-C001.png`，约束青年与长者面部、服装、腰鼓和鼓场；实际成功调用只提供这一张参考图。此前含两张参考图的复杂调用超时，未产生输出，保留为失败尝试，不推断原因。

> Generate a new 16:9 cinematic animated-film medium shot based on the referenced Loess Plateau waist-drum troupe. Only TWO prominently visible people: the tall young male leader in a white Shaanbei head towel and cream cotton shirt, and the lean older gray-bearded drummer in a dark cap and indigo shirt. Preserve their recognizable faces, clothing and red waist drums. Put them shoulder to shoulder in the village square, waist-up, with their faces large, sharp and expressive. Each holds two wooden drumsticks naturally, one drum strapped to each waist. Any crowd is far behind and softly out of focus. Warm side sunlight, restrained 3D animated-feature skin and fabric, smooth broad loess hills and earthen walls, shallow depth of field. No extra foreground people, no duplicated faces, no floating sticks or drums, no text.

输出：`CHV04-DRUM-TWO-SHOT-C001.png`，SHA256 `0E0A6543E08B573269FE416F02723960F739A9F51B6EC7B462CEC8F05661F3C3`。

## CHV09-DRUM-LOW-LUNGE-C001

输入参考：`CHV04-DRUM-TWO-SHOT-C001.png`，仅约束青年鼓手身份、服装、腰鼓和村景；另参考用户视频 `(34)`、`(35)` 的动作观察形成文字描述，视频没有直接输入 imagegen。

> Create a new cinematic 16:9 full-body action keyframe for the SAME tall young male Loess Plateau waist-drum leader in the reference image: preserve his recognizable lean face, soft white Shaanbei head towel, cream cotton shirt, dark vest, dark trousers, one small red waist drum strapped securely at the front. Place him ALONE in the same warm earthen village square, at the START of an authentic energetic waist-drum phrase: a wide low horse stance, left knee deeply bent and bearing weight, right leg extended outward with foot grounded, pelvis and ribcage rotated slightly toward camera, one drumstick arm sweeping outward at shoulder height, the other bent near the waist drum ready to strike. He holds exactly one short wooden stick in each hand; narrow red silk streamers tied to the stick ends trail with motion, not floating independently. Both feet and the drum strap obey gravity. The pose should read as a powerful dance movement, not a relaxed marching pose. Keep his whole body and ground contact visible with room for the next side-step. Filmic stylized 3D animation, coherent broad loess hillside shapes, warm directional late-afternoon light, controlled dust near the feet, natural anatomy and dynamic silhouette. No other foreground person, no extra limbs, sticks or drums, no text. Reference image controls identity/costume/drum only; rebuild the action pose and framing.

输出：`CHV09-DRUM-LOW-LUNGE-C001.png`，SHA256 `52108BE3F55A89A757C418AB4F954EB111C92F098C736752AFF18E9263CA9BC2`。生成结果的承重弓步方向与提示词中的左右腿描述相反，故后续镜头按**实际画面中的低位承重腿**作为动作基线，不把提示词方向当事实。

## KF-BIG-DRUM-SINGLE-C001

输入参考：`assets/chatgpt-v001/BG02-VILLAGE-SQUARE-C001.png`，仅约束村口空间和光线。人物与大鼓是新建；用户视频中的字幕、地标、服饰和音乐不是输入图。

> Create a cinematic 16:9 animated-feature keyframe for the same warm Loess Plateau village square shown in the reference background. Preserve the open earthen square, rough stone walls, modest plaster houses, red cloth at the right, golden late-afternoon light and distant rounded loess hills. In the open foreground place ONE large traditional red barrel drum securely mounted on a heavy dark timber stand; the round taut drumhead is clearly visible at a three-quarter angle, with the frame legs planted on the ground. ONE young adult female village drummer stands at frame left of the drum, in a soft dark indigo vest over a muted red cotton shirt, dark trousers and cloth shoes, hair tied back; she is a supporting performer, visually distinct from the returning braided woman. Give her a clear expressive face and believable body proportions. She holds exactly TWO short thick padded wooden mallets: her right mallet raised just before a decisive downward strike, her left mallet lowered at her side. Her knees flex and weight settles into the front foot, torso coiled; no hit has happened yet. The fixed drum and her face are the focal subjects, with a few distant villagers only as soft background silhouettes. Filmic stylized 3D animation, broad coherent earth forms, soft volumetric dust, restrained material texture and shallow depth of field. No text, logos, banners, stage, second drum, extra person, duplicate mallet, floating object or toy-like scenery. Reference image controls geography and lighting only; newly create the drum and performer.

输出：`KF-BIG-DRUM-SINGLE-C001.png`，SHA256 `A6035B4DF01B69469A1A02453A592C82B920132C15121579A233CD0689B49FAA`。
