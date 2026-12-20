/* User interface languages: English (source text), German, Italian, French, Russian.
 * The page text is English; every translatable text node and title/aria-label is looked up here by its whitespace-collapsed English text and
 * swapped in place (the original is kept, so switching back and forth is lossless). Script code calls I18N.t('English text') for dynamic texts.
 * Not translated: landmark and place names, the credits of the 3D models, the Messier descriptions, the CSV column names. */
(() => {
  const LANGS = [['en', 'English'], ['de', 'Deutsch'], ['it', 'Italiano'], ['fr', 'Français'], ['ru', 'Русский']];
  const IDX = { en: 0, de: 1, it: 2, fr: 3, ru: 4 };
  // [en, de, it, fr, ru]
  const E = [
    ['Help', 'Hilfe', 'Aiuto', 'Aide', 'Справка'], ['Close', 'Schließen', 'Chiudi', 'Fermer', 'Закрыть'], ['About', 'Über das Modell', 'Informazioni', 'À propos', 'О модели'],
    ['Credits and data', 'Quellen und Daten', 'Crediti e dati', 'Crédits et données', 'Источники и данные'],
    ['View', 'Ansicht', 'Vista', 'Vue', 'Вид'],
    ['Minimize / restore', 'Minimieren / Wiederherstellen', 'Riduci / ripristina', 'Réduire / restaurer', 'Свернуть / развернуть'],
    ['Manhattan, stylized 3D model', 'Manhattan, stilisiertes 3D-Modell', 'Manhattan, modello 3D stilizzato', 'Manhattan, modèle 3D stylisé', 'Манхэттен, стилизованная 3D-модель'],
    ['Real building footprints and roof heights for Manhattan (', 'Echte Gebäudegrundrisse und Dachhöhen von Manhattan (', 'Impronte reali degli edifici e altezze dei tetti di Manhattan (', 'Emprises réelles des bâtiments et hauteurs de toit de Manhattan (', 'Реальные контуры зданий и высоты крыш Манхэттена ('],
    ['loading…', 'lädt …', 'caricamento …', 'chargement …', 'загрузка …'],
    ['). Street grid rotated 29° from true north. 1 unit = 100 m; building heights are exaggerated 1.5×.', '). Straßenraster um 29° gegen geografisch Nord gedreht. 1 Einheit = 100 m; Gebäudehöhen sind 1,5-fach überhöht.', '). Reticolo stradale ruotato di 29° rispetto al nord geografico. 1 unità = 100 m; le altezze degli edifici sono esagerate di 1,5×.', '). Grille des rues tournée de 29° par rapport au nord géographique. 1 unité = 100 m ; hauteurs des bâtiments exagérées de 1,5×.', '). Уличная сетка повёрнута на 29° от истинного севера. 1 единица = 100 м; высоты зданий преувеличены в 1,5 раза.'],
    [' buildings', ' Gebäude', ' edifici', ' bâtiments', ' зданий'],
    ['Display options', 'Anzeigeoptionen', 'Opzioni di visualizzazione', "Options d'affichage", 'Параметры отображения'],
    ['Shadows', 'Schatten', 'Ombre', 'Ombres', 'Тени'],
    ['Streets and avenues', 'Straßen und Avenues', 'Strade e avenue', 'Rues et avenues', 'Улицы и авеню'],
    ['Labels', 'Beschriftungen', 'Etichette', 'Étiquettes', 'Подписи'],
    ['Traffic (cabs, buses, cars)', 'Verkehr (Taxis, Busse, Autos)', 'Traffico (taxi, autobus, auto)', 'Circulation (taxis, bus, voitures)', 'Транспорт (такси, автобусы, машины)'],
    ['Reflections in the water (skyline, ferry lights)', 'Spiegelungen im Wasser (Skyline, Fährenlichter)', "Riflessi nell'acqua (skyline, luci dei traghetti)", "Reflets dans l'eau (skyline, lumières des ferries)", 'Отражения в воде (силуэт города, огни паромов)'],
    ['Panther and hyena chase the rider (ride)', 'Panther und Hyäne verfolgen den Fahrer (Fahrt)', 'Pantera e iena inseguono il ciclista (corsa)', 'Panthère et hyène poursuivent le cycliste (course)', 'Пантера и гиена преследуют велосипедиста (заезд)'],
    ['Sound effects (laser, fireworks, rocket)', 'Soundeffekte (Laser, Feuerwerk, Rakete)', 'Effetti sonori (laser, fuochi, razzo)', 'Effets sonores (laser, feu d\'artifice, fusée)', 'Звуковые эффекты (лазер, фейерверк, ракета)'],
    ['Paths in Central Park', 'Wege im Central Park', 'Sentieri a Central Park', 'Chemins de Central Park', 'Дорожки Центрального парка'],
    ['Fisheye lens (magnified centre, compressed edges, about 90°)', 'Fisheye-Objektiv (Mitte vergrößert, Rand gestaucht, etwa 90°)', 'Obiettivo fisheye (centro ingrandito, bordi compressi, circa 90°)', 'Objectif fisheye (centre agrandi, bords compressés, environ 90°)', 'Объектив «рыбий глаз» (центр увеличен, края сжаты, около 90°)'],
    ['Navigation:', 'Navigation:', 'Navigazione:', 'Navigation :', 'Управление:'],
    ['drag to look around (up to the zenith), Shift+drag to pan sideways and up/down · scroll or pinch to move forward and back · W/A/S/D or arrows to move, Space/E up, C/Q down, Shift faster · click to fly to a point, double-click to get close, right-click to open that place in Google Earth, click the sky to turn toward it. Buildings block the way; fly low to walk the streets.',
      'Ziehen zum Umsehen (bis zum Zenit), Umschalt+Ziehen zum seitlichen und vertikalen Verschieben · Scrollen oder Zwei-Finger-Zoom zum Vor- und Zurückbewegen · W/A/S/D oder Pfeiltasten zum Gehen, Leertaste/E hoch, C/Q runter, Umschalt schneller · Klick fliegt zu einem Punkt, Doppelklick geht nah heran, Rechtsklick öffnet den Ort in Google Earth, Klick in den Himmel dreht dorthin. Gebäude versperren den Weg; tief fliegen, um durch die Straßen zu gehen.',
      "trascina per guardarti intorno (fino allo zenit), Maiusc+trascina per spostarti di lato e in alto/basso · scorri o pizzica per avanzare e indietreggiare · W/A/S/D o frecce per muoverti, Spazio/E su, C/Q giù, Maiusc più veloce · clic per volare a un punto, doppio clic per avvicinarti, clic destro per aprire il luogo in Google Earth, clic sul cielo per voltarti. Gli edifici bloccano il passaggio; vola basso per camminare per le strade.",
      "faites glisser pour regarder autour (jusqu'au zénith), Maj+glisser pour vous déplacer latéralement et en hauteur · molette ou pincement pour avancer et reculer · W/A/S/D ou flèches pour marcher, Espace/E monter, C/Q descendre, Maj plus vite · clic pour voler vers un point, double-clic pour s'approcher, clic droit pour ouvrir le lieu dans Google Earth, clic sur le ciel pour s'y tourner. Les bâtiments bloquent le passage ; volez bas pour marcher dans les rues.",
      'перетаскивание — осмотреться (до зенита), Shift+перетаскивание — сдвиг в стороны и вверх/вниз · колесо или щипок — вперёд и назад · W/A/S/D или стрелки — движение, Пробел/E вверх, C/Q вниз, Shift быстрее · щелчок — лететь в точку, двойной щелчок — приблизиться, правый щелчок — открыть место в Google Earth, щелчок по небу — повернуться к нему. Здания преграждают путь; летите низко, чтобы идти по улицам.'],
    ['Sky', 'Himmel', 'Cielo', 'Ciel', 'Небо'],
    ['Look up at the sky (U)', 'In den Himmel schauen (U)', 'Guarda il cielo (U)', 'Regarder le ciel (U)', 'Посмотреть на небо (U)'],
    ['Night mode (astronomical sky)', 'Nachtmodus (astronomischer Himmel)', 'Modalità notte (cielo astronomico)', 'Mode nuit (ciel astronomique)', 'Ночной режим (астрономическое небо)'],
    ['New York time', 'New Yorker Zeit', 'Ora di New York', 'Heure de New York', 'Нью-Йоркское время'],
    ['Now', 'Jetzt', 'Ora', 'Maintenant', 'Сейчас'],
    ['−1 h', '−1 Std.', '−1 h', '−1 h', '−1 ч'],
    ['+1 h', '+1 Std.', '+1 h', '+1 h', '+1 ч'],
    ['Next night', 'Nächste Nacht', 'Prossima notte', 'Nuit suivante', 'Следующая ночь'],
    ['Moon', 'Mond', 'Luna', 'Lune', 'Луна'],
    ['Speed', 'Tempo', 'Velocità', 'Vitesse', 'Скорость'],
    ['paused', 'Pause', 'in pausa', 'en pause', 'пауза'],
    ['1 min/s', '1 Min./s', '1 min/s', '1 min/s', '1 мин/с'],
    ['10 min/s', '10 Min./s', '10 min/s', '10 min/s', '10 мин/с'],
    ['1 h/s', '1 Std./s', '1 h/s', '1 h/s', '1 ч/с'],
    ['Windows switch on and off at random', 'Fenster gehen zufällig an und aus', 'Le finestre si accendono e spengono a caso', "Les fenêtres s'allument et s'éteignent au hasard", 'Окна случайно включаются и выключаются'],
    ['Messier objects (110, with names)', 'Messier-Objekte (110, mit Namen)', 'Oggetti di Messier (110, con nomi)', 'Objets de Messier (110, avec noms)', 'Объекты Мессье (110, с названиями)'],
    ['Marker colour: galaxy yellow, globular cluster gold, open cluster blue, planetary nebula green, emission nebula red, supernova remnant violet. Sizes are true angular sizes; most objects are not visible to the naked eye. Click an object to open a window with a description and, for 19 objects, a public-domain NASA/ESA photo (via Wikimedia Commons).',
      'Markerfarbe: Galaxie gelb, Kugelsternhaufen gold, offener Haufen blau, planetarischer Nebel grün, Emissionsnebel rot, Supernova-Überrest violett. Die Größen sind die wahren Winkelgrößen; die meisten Objekte sind mit bloßem Auge nicht sichtbar. Ein Klick auf ein Objekt öffnet ein Fenster mit Beschreibung und, bei 19 Objekten, einem gemeinfreien NASA/ESA-Foto (über Wikimedia Commons).',
      "Colore dei marcatori: galassia gialla, ammasso globulare oro, ammasso aperto blu, nebulosa planetaria verde, nebulosa a emissione rossa, resto di supernova viola. Le dimensioni sono le vere dimensioni angolari; la maggior parte degli oggetti non è visibile a occhio nudo. Un clic su un oggetto apre una finestra con la descrizione e, per 19 oggetti, una foto NASA/ESA di pubblico dominio (tramite Wikimedia Commons).",
      "Couleur des marqueurs : galaxie jaune, amas globulaire or, amas ouvert bleu, nébuleuse planétaire verte, nébuleuse en émission rouge, rémanent de supernova violet. Les tailles sont les vraies tailles angulaires ; la plupart des objets ne sont pas visibles à l'œil nu. Un clic sur un objet ouvre une fenêtre avec une description et, pour 19 objets, une photo NASA/ESA du domaine public (via Wikimedia Commons).",
      'Цвет маркеров: галактика — жёлтый, шаровое скопление — золотой, рассеянное скопление — синий, планетарная туманность — зелёный, эмиссионная туманность — красный, остаток сверхновой — фиолетовый. Размеры соответствуют истинным угловым; большинство объектов не видно невооружённым глазом. Щелчок по объекту открывает окно с описанием и, для 19 объектов, фотографией NASA/ESA из общественного достояния (через Wikimedia Commons).'],
    ['City light pollution (only bright stars)', 'Lichtverschmutzung der Stadt (nur helle Sterne)', 'Inquinamento luminoso della città (solo stelle brillanti)', 'Pollution lumineuse de la ville (seulement les étoiles brillantes)', 'Засветка города (только яркие звёзды)'],
    ['Ergometer', 'Ergometer', 'Ergometro', 'Ergomètre', 'Велотренажёр'],
    ['One-way ride on yellow lane from the Whitehall ferry terminal to the Inwood Hill Nature Center at the northern tip of Manhattan (about 22 km). Without an ergometer it is a simulation: the Up/Down arrow keys set the speed (Shift: 5 km/h steps).',
      'Einfache Fahrt auf gelber Spur vom Whitehall-Fährterminal zum Inwood Hill Nature Center an der Nordspitze Manhattans (etwa 22 km). Ohne Ergometer ist es eine Simulation: Die Pfeiltasten Auf/Ab setzen die Geschwindigkeit (Umschalt: 5-km/h-Schritte).',
      "Percorso di sola andata su corsia gialla dal terminal dei traghetti di Whitehall all'Inwood Hill Nature Center, all'estremità nord di Manhattan (circa 22 km). Senza ergometro è una simulazione: i tasti freccia Su/Giù impostano la velocità (Maiusc: passi di 5 km/h).",
      "Trajet simple sur une voie jaune du terminal des ferries de Whitehall à l'Inwood Hill Nature Center, à la pointe nord de Manhattan (environ 22 km). Sans ergomètre, c'est une simulation : les flèches Haut/Bas règlent la vitesse (Maj : pas de 5 km/h).",
      'Поездка в один конец по жёлтой полосе от паромного терминала Уайтхолл до Inwood Hill Nature Center на северной оконечности Манхэттена (около 22 км). Без тренажёра это симуляция: стрелки вверх/вниз задают скорость (Shift: шаг 5 км/ч).'],
    ['Weight rider + bike (kg)', 'Gewicht Fahrer + Rad (kg)', 'Peso ciclista + bici (kg)', 'Poids cycliste + vélo (kg)', 'Вес велосипедиста + велосипед (кг)'],
    ['Reference power of the four riders (W)', 'Referenzleistung der vier Mitfahrer (W)', 'Potenza di riferimento dei quattro ciclisti (W)', 'Puissance de référence des quatre coureurs (W)', 'Опорная мощность четырёх соперников (Вт)'],
    ['Scatter of their power (%)', 'Streuung ihrer Leistung (%)', 'Dispersione della loro potenza (%)', 'Dispersion de leur puissance (%)', 'Разброс их мощности (%)'],
    ['Connect ergometer (Bluetooth)', 'Ergometer verbinden (Bluetooth)', 'Collega ergometro (Bluetooth)', "Connecter l'ergomètre (Bluetooth)", 'Подключить тренажёр (Bluetooth)'],
    ['Start ride', 'Fahrt starten', 'Avvia il percorso', 'Démarrer la course', 'Начать поездку'],
    ['Download ride log (CSV)', 'Fahrtprotokoll herunterladen (CSV)', 'Scarica il log del percorso (CSV)', 'Télécharger le journal de course (CSV)', 'Скачать журнал поездки (CSV)'],
    ['Sights', 'Sehenswürdigkeiten', 'Luoghi di interesse', 'Sites', 'Достопримечательности'],
    ['Brooklyn Bridge, Rockefeller Center, St. Patrick\'s Cathedral, Grand Central Terminal, the UN and the Staten Island ferry terminals and ferries are procedural models (Rockefeller tower and Radio City on the real footprints).',
      'Brooklyn Bridge, Rockefeller Center, St. Patrick\'s Cathedral, Grand Central Terminal, UNO-Gebäude sowie die Fährterminals und Fähren von Staten Island sind prozedurale Modelle (Rockefeller-Turm und Radio City auf den echten Grundrissen).',
      "Il Brooklyn Bridge, il Rockefeller Center, la cattedrale di San Patrizio, il Grand Central Terminal, l'ONU e i terminal e i traghetti di Staten Island sono modelli procedurali (torre Rockefeller e Radio City sulle impronte reali).",
      "Le pont de Brooklyn, le Rockefeller Center, la cathédrale Saint-Patrick, Grand Central Terminal, l'ONU ainsi que les terminaux et ferries de Staten Island sont des modèles procéduraux (tour Rockefeller et Radio City sur les emprises réelles).",
      'Бруклинский мост, Рокфеллеровский центр, собор Святого Патрика, вокзал Гранд-Сентрал, здание ООН, а также терминалы и паромы Статен-Айленда — процедурные модели (башня Рокфеллера и Radio City на реальных контурах).'],
    ['Facade textures are procedural (windows; brick, sandstone, concrete or glass assigned by a hash, not from real material data). Building data: NYC Open Data (Building Footprints, Borough Boundaries, Parks, Street Centerline). Road widths are assumed (avenues 24 m, streets 15 m), sidewalks (4.5 m, light concrete) are generated around each footprint; the footpaths, water bodies, meadows and woods of Central Park are © OpenStreetMap contributors (ODbL). Terrain heights: AWS Terrain Tiles (USGS 3DEP and other open elevation data), 20 m grid, exaggerated 1.5× like the buildings. The New Jersey shore is hand-drawn. All data is embedded, so the page also opens from file://.',
      'Die Fassadentexturen sind prozedural (Fenster; Backstein, Sandstein, Beton oder Glas per Zufallswert zugewiesen, nicht aus echten Materialdaten). Gebäudedaten: NYC Open Data (Building Footprints, Borough Boundaries, Parks, Street Centerline). Straßenbreiten sind angenommen (Avenues 24 m, Straßen 15 m), Gehwege (4,5 m, heller Beton) werden um jeden Grundriss erzeugt; die Fußwege, Gewässer, Wiesen und Wälder des Central Park sind © OpenStreetMap-Mitwirkende (ODbL). Geländehöhen: AWS Terrain Tiles (USGS 3DEP und andere offene Höhendaten), 20-m-Raster, wie die Gebäude 1,5-fach überhöht. Die Küste von New Jersey ist von Hand gezeichnet. Alle Daten sind eingebettet, die Seite öffnet sich daher auch von file://.',
      "Le texture delle facciate sono procedurali (finestre; mattoni, arenaria, cemento o vetro assegnati in modo pseudocasuale, non da dati reali sui materiali). Dati degli edifici: NYC Open Data (Building Footprints, Borough Boundaries, Parks, Street Centerline). Le larghezze stradali sono ipotizzate (avenue 24 m, strade 15 m), i marciapiedi (4,5 m, cemento chiaro) sono generati attorno a ogni impronta; i sentieri, i corpi d'acqua, i prati e i boschi di Central Park sono © contributori di OpenStreetMap (ODbL). Quote del terreno: AWS Terrain Tiles (USGS 3DEP e altri dati aperti), griglia di 20 m, esagerate di 1,5× come gli edifici. La costa del New Jersey è disegnata a mano. Tutti i dati sono incorporati, quindi la pagina si apre anche da file://.",
      "Les textures de façade sont procédurales (fenêtres ; brique, grès, béton ou verre attribués par hachage, pas à partir de données réelles de matériaux). Données des bâtiments : NYC Open Data (Building Footprints, Borough Boundaries, Parks, Street Centerline). Les largeurs de rues sont supposées (avenues 24 m, rues 15 m), les trottoirs (4,5 m, béton clair) sont générés autour de chaque emprise ; les sentiers, plans d'eau, prairies et bois de Central Park sont © contributeurs d'OpenStreetMap (ODbL). Altitudes du terrain : AWS Terrain Tiles (USGS 3DEP et autres données ouvertes), grille de 20 m, exagérées de 1,5× comme les bâtiments. La côte du New Jersey est dessinée à la main. Toutes les données sont intégrées, la page s'ouvre donc aussi depuis file://.",
      'Текстуры фасадов процедурные (окна; кирпич, песчаник, бетон или стекло назначаются по хэшу, а не по реальным данным о материалах). Данные о зданиях: NYC Open Data (Building Footprints, Borough Boundaries, Parks, Street Centerline). Ширина дорог принята условно (авеню 24 м, улицы 15 м), тротуары (4,5 м, светлый бетон) строятся вокруг каждого контура; пешеходные дорожки, водоёмы, луга и леса Центрального парка © участники OpenStreetMap (ODbL). Высоты рельефа: AWS Terrain Tiles (USGS 3DEP и другие открытые данные), сетка 20 м, преувеличены в 1,5 раза, как здания. Берег Нью-Джерси нарисован вручную. Все данные встроены, поэтому страница открывается и с file://.'],
    ['One navigation mode: see the notes above.', 'Ein Navigationsmodus: siehe die Hinweise oben.', 'Una sola modalità di navigazione: vedi le note sopra.', 'Un seul mode de navigation : voir les notes ci-dessus.', 'Один режим навигации: см. заметки выше.'],
    ['Speedometer', 'Tachometer', 'Tachimetro', 'Compteur de vitesse', 'Спидометр'],
    ['W (3 s)', 'W (3 s)', 'W (3 s)', 'W (3 s)', 'Вт (3 с)'],
    ['rpm', 'U/min', 'giri/min', 'tr/min', 'об/мин'],
    ['gradient %', 'Steigung %', 'pendenza %', 'pente %', 'уклон %'],
    ['resistance', 'Widerstand', 'resistenza', 'résistance', 'сопротивление'],
    ['time', 'Zeit', 'tempo', 'temps', 'время'],
    ['Pause', 'Pause', 'Pausa', 'Pause', 'Пауза'],
    ['Resume', 'Weiter', 'Riprendi', 'Reprendre', 'Продолжить'],
    ['Camera', 'Kamera', 'Telecamera', 'Caméra', 'Камера'],
    ['Log (CSV)', 'Protokoll (CSV)', 'Log (CSV)', 'Journal (CSV)', 'Журнал (CSV)'],
    ['End ride', 'Fahrt beenden', 'Termina', 'Terminer', 'Закончить'],
    ['Compass, north indicator', 'Kompass, Nordanzeige', 'Bussola, indicatore del nord', 'Boussole, indicateur du nord', 'Компас, указатель севера'],
    ['N', 'N', 'N', 'N', 'С'],
    ['of', 'von', 'di', 'sur', 'из'],
    ['You', 'Du', 'Tu', 'Toi', 'Ты'],
    ['Tom', 'Hans', 'Marco', 'Luc', 'Иван'], ['Sam', 'Lena', 'Sofia', 'Marie', 'Анна'],        // names of the four companions
    ['Max', 'Karl', 'Luca', 'Paul', 'Олег'], ['Kim', 'Fritz', 'Gino', 'Jean', 'Пётр'],
    ['Finished in', 'Im Ziel nach', 'Arrivo in', 'Arrivée en', 'Финиш за'],
    ['Times Square (LED screens)', 'Times Square (LED-Bildschirme)', 'Times Square (schermi LED)', 'Times Square (écrans LED)', 'Таймс-сквер (LED-экраны)'],
    ["Jet d'eau (Reservoir)", "Jet d'eau (Reservoir)", "Jet d'eau (Reservoir)", "Jet d'eau (réservoir)", 'Фонтан-гейзер (водохранилище)'],
    ['Falcon X rocket (end of the ride)', 'Falcon-X-Rakete (Ende der Strecke)', 'Razzo Falcon X (fine del percorso)', 'Fusée Falcon X (fin du parcours)', 'Ракета Falcon X (конец трассы)'],
    ['Laser show (start of the ride)', 'Lasershow (Start der Fahrt)', 'Spettacolo laser (partenza)', 'Spectacle laser (départ)', 'Лазерное шоу (старт заезда)'],
    ['Fireworks (park entrance)', 'Feuerwerk (Parkeingang)', "Fuochi d'artificio (ingresso del parco)", "Feu d'artifice (entrée du parc)", 'Фейерверк (вход в парк)'],
    ['Staten Island Ferry (Whitehall)', 'Staten-Island-Fähre (Whitehall)', 'Traghetto di Staten Island (Whitehall)', 'Ferry de Staten Island (Whitehall)', 'Паром Статен-Айленда (Уайтхолл)'],
    ['Ergometer connected. Press Start ride, the ride begins with the first pedal stroke.', 'Ergometer verbunden. Auf „Fahrt starten“ drücken, die Fahrt beginnt mit dem ersten Pedaltritt.', 'Ergometro collegato. Premi «Avvia il percorso»: il percorso parte con la prima pedalata.', "Ergomètre connecté. Appuyez sur « Démarrer la course » ; la course commence au premier coup de pédale.", 'Тренажёр подключён. Нажмите «Начать поездку»: поездка начнётся с первого оборота педалей.'],
    ['No data from the ergometer for 3 s', 'Seit 3 s keine Daten vom Ergometer', 'Nessun dato dall’ergometro da 3 s', 'Aucune donnée de l’ergomètre depuis 3 s', 'Нет данных от тренажёра уже 3 с'],
    ['Ergometer not connected', 'Ergometer nicht verbunden', 'Ergometro non collegato', 'Ergomètre non connecté', 'Тренажёр не подключён'],
    ['Ergometer lost, the ride goes on as a demo', 'Ergometer verloren, die Fahrt läuft als Demo weiter', 'Ergometro perso, il percorso continua come demo', "Ergomètre perdu, la course continue en démo", 'Связь с тренажёром потеряна, поездка продолжается как демо'],
    ['Ergometer server not reachable', 'Ergometer-Server nicht erreichbar', 'Server dell’ergometro non raggiungibile', "Serveur de l’ergomètre injoignable", 'Сервер тренажёра недоступен'],
    ['Simulation: Up/Down arrow = speed (starts at the speed of the reference power)', 'Simulation: Pfeil Auf/Ab = Geschwindigkeit (Start mit der Geschwindigkeit der Referenzleistung)', 'Simulazione: freccia Su/Giù = velocità (parte dalla velocità della potenza di riferimento)', 'Simulation : flèche Haut/Bas = vitesse (démarre à la vitesse de la puissance de référence)', 'Симуляция: стрелка вверх/вниз = скорость (старт со скоростью опорной мощности)'],
    ['Waiting for the first pedal stroke', 'Warte auf den ersten Pedaltritt', 'In attesa della prima pedalata', 'En attente du premier coup de pédale', 'Ожидание первого оборота педалей'],
    ['No data yet: the log fills once per second after the start.', 'Noch keine Daten: Das Protokoll füllt sich ab dem Start einmal pro Sekunde.', 'Ancora nessun dato: il log si riempie una volta al secondo dopo la partenza.', 'Pas encore de données : le journal se remplit une fois par seconde après le départ.', 'Данных пока нет: журнал заполняется раз в секунду после старта.'],
    ['This browser has no Web Bluetooth. Use Chrome, Edge or Brave, or serve the page from the ergometer server.', 'Dieser Browser hat kein Web Bluetooth. Chrome, Edge oder Brave verwenden oder die Seite vom Ergometer-Server laden.', 'Questo browser non supporta Web Bluetooth. Usa Chrome, Edge o Brave, oppure carica la pagina dal server dell’ergometro.', 'Ce navigateur ne gère pas Web Bluetooth. Utilisez Chrome, Edge ou Brave, ou servez la page depuis le serveur de l’ergomètre.', 'В этом браузере нет Web Bluetooth. Используйте Chrome, Edge или Brave либо откройте страницу с сервера тренажёра.'],
    ['No dark time with the Moon up within a month.', 'Innerhalb eines Monats keine dunkle Zeit mit Mond am Himmel.', 'Nessun periodo buio con la Luna alta entro un mese.', 'Aucune période sombre avec la Lune levée dans le mois.', 'В течение месяца нет тёмного времени с Луной над горизонтом.'],
    // sky info line
    ['Sun', 'Sonne', 'Sole', 'Soleil', 'Солнце'], ['alt', 'Höhe', 'alt.', 'haut.', 'выс.'], ['az', 'Az.', 'az.', 'az.', 'аз.'], ['lit', 'beleuchtet', 'illuminata', 'éclairée', 'освещена'],
    ['up', 'oben', 'sopra l’orizzonte', 'levé', 'над горизонтом'], ['civil twilight', 'bürgerliche Dämmerung', 'crepuscolo civile', 'crépuscule civil', 'гражданские сумерки'],
    ['nautical twilight', 'nautische Dämmerung', 'crepuscolo nautico', 'crépuscule nautique', 'навигационные сумерки'], ['astronomical twilight', 'astronomische Dämmerung', 'crepuscolo astronomico', 'crépuscule astronomique', 'астрономические сумерки'],
    ['night', 'Nacht', 'notte', 'nuit', 'ночь'], ['new moon', 'Neumond', 'luna nuova', 'nouvelle lune', 'новолуние'], ['full moon', 'Vollmond', 'luna piena', 'pleine lune', 'полнолуние'],
    ['waxing crescent', 'zunehmende Sichel', 'luna crescente (falce)', 'premier croissant', 'растущий серп'], ['waning crescent', 'abnehmende Sichel', 'luna calante (falce)', 'dernier croissant', 'убывающий серп'],
    ['waxing quarter', 'zunehmendes erstes Viertel', 'primo quarto', 'premier quartier', 'первая четверть'], ['waning quarter', 'abnehmendes letztes Viertel', 'ultimo quarto', 'dernier quartier', 'последняя четверть'],
    ['waxing gibbous', 'zunehmender Mond (dick)', 'gibbosa crescente', 'gibbeuse croissante', 'растущая луна (горб)'], ['waning gibbous', 'abnehmender Mond (dick)', 'gibbosa calante', 'gibbeuse décroissante', 'убывающая луна (горб)'],
    ['NE', 'NO', 'NE', 'NE', 'СВ'], ['E', 'O', 'E', 'E', 'В'], ['SE', 'SO', 'SE', 'SE', 'ЮВ'], ['S', 'S', 'S', 'S', 'Ю'], ['SW', 'SW', 'SO', 'SO', 'ЮЗ'], ['W', 'W', 'O', 'O', 'З'], ['NW', 'NW', 'NO', 'NO', 'СЗ'],
  ];
  const D = new Map(E.map(r => [r[0], r]));
  const FLAG = {   // flags as small SVG images (emoji flags do not render on every system)
    en: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 30"><clipPath id="t"><path d="M30 15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath><path d="M0 0v30h60v-30z" fill="#00247d"/><path d="M0 0l60 30m0-30l-60 30" stroke="#fff" stroke-width="6"/><path d="M0 0l60 30m0-30l-60 30" clip-path="url(#t)" stroke="#cf142b" stroke-width="4"/><path d="M30 0v30m-30-15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30m-30-15h60" stroke="#cf142b" stroke-width="6"/></svg>',
    de: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5 3"><rect width="5" height="3" fill="#ffce00"/><rect width="5" height="2" fill="#d00"/><rect width="5" height="1" fill="#000"/></svg>',
    it: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3 2"><rect width="3" height="2" fill="#fff"/><rect width="1" height="2" fill="#009246"/><rect x="2" width="1" height="2" fill="#ce2b37"/></svg>',
    fr: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3 2"><rect width="3" height="2" fill="#fff"/><rect width="1" height="2" fill="#002395"/><rect x="2" width="1" height="2" fill="#ed2939"/></svg>',
    ru: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3 2"><rect width="3" height="2" fill="#fff"/><rect y="0.667" width="3" height="1.333" fill="#0039a6"/><rect y="1.333" width="3" height="0.667" fill="#d52b1e"/></svg>',
  };
  const flagUrl = c => 'url("data:image/svg+xml,' + encodeURIComponent(FLAG[c]) + '")';
  const norm = s => s.replace(/\s+/g, ' ').trim();
  const I18N = { lang: 'en', LANGS };
  I18N.t = en => { const r = D.get(en); return r && I18N.lang !== 'en' ? r[IDX[I18N.lang]] : en; };
  const ATTRS = ['title', 'aria-label'];
  function apply(root) {
    const lang = I18N.lang, ix = IDX[lang];
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (n.parentNode && /^(SCRIPT|STYLE)$/.test(n.parentNode.tagName)) continue;
      if (n.__en === undefined) { const k = norm(n.nodeValue); n.__en = D.has(k) ? k : null; n.__lead = (n.nodeValue.match(/^\s*/) || [''])[0]; n.__trail = (n.nodeValue.match(/\s*$/) || [''])[0]; }
      if (n.__en) { const r = D.get(n.__en), v = lang === 'en' ? r[0] : r[ix]; n.nodeValue = n.__lead + v + n.__trail; }
    }
    root.querySelectorAll('[title],[aria-label]').forEach(el => {
      for (const a of ATTRS) {
        if (!el.hasAttribute(a)) continue; const key = 'en' + (a === 'title' ? 'Title' : 'Aria');
        if (el.dataset[key] === undefined) el.dataset[key] = D.has(norm(el.getAttribute(a))) ? norm(el.getAttribute(a)) : '';
        if (el.dataset[key]) el.setAttribute(a, lang === 'en' ? el.dataset[key] : D.get(el.dataset[key])[ix]);
      }
    });
  }
  I18N.apply = apply;
  I18N.set = lang => {
    if (!(lang in IDX)) lang = 'en';
    I18N.lang = lang; try { localStorage.setItem('lang', lang); } catch { }
    document.documentElement.lang = lang;
    apply(document.body);
    const b = document.getElementById('langBtn'); if (b) b.style.backgroundImage = flagUrl(lang);
    document.querySelectorAll('#langMenu button').forEach(x => x.classList.toggle('on', x.dataset.lang === lang));
    window.dispatchEvent(new Event('langchange'));
  };
  function init() {
    const q = new URLSearchParams(location.search).get('lang'); let saved = null; try { saved = localStorage.getItem('lang'); } catch { }
    const nav = (navigator.language || 'en').slice(0, 2);
    const menu = document.createElement('div'); menu.id = 'langMenu'; menu.hidden = true;
    for (const [c, name] of LANGS) { const b = document.createElement('button'); b.type = 'button'; b.dataset.lang = c; b.innerHTML = '<i></i>' + name; b.firstChild.style.backgroundImage = flagUrl(c); b.onclick = () => { I18N.set(c); menu.hidden = true; }; menu.appendChild(b); }
    const btn = document.createElement('button'); btn.id = 'langBtn'; btn.type = 'button'; btn.title = 'Language'; btn.setAttribute('aria-label', 'Language');
    btn.onclick = e => { e.stopPropagation(); menu.hidden = !menu.hidden; };
    document.addEventListener('click', () => { menu.hidden = true; });
    document.body.append(btn, menu);
    I18N.set(q in IDX ? q : saved in IDX ? saved : nav in IDX ? nav : 'en');
  }
  window.I18N = I18N; window.tr = I18N.t;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
