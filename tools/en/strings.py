# Traduzioni italiano → inglese usate da build.py.
# Ogni voce è una coppia (testo italiano, testo inglese). Gli spazi e gli a capo
# nel testo italiano sono flessibili: "a b" trova anche "a\n    b" nel sorgente.
# Se modifichi un testo in una pagina italiana, aggiorna qui la chiave e la traduzione:
# build.py si ferma con un errore se una voce della pagina non si trova più.

# Voci comuni a tutte le pagine progetto (facoltative: possono anche non comparire)
COMMON = [
    ('aria-label="Cambia tema chiaro/scuro" title="Cambia tema chiaro/scuro"',
     'aria-label="Toggle light/dark theme" title="Toggle light/dark theme"'),
    ('>Contatti</a>', '>Contact</a>'),
    ('>Chi sono</a>', '>About</a>'),
    ('>Progetti</a>', '>Projects</a>'),
    ('>Competenze</a>', '>Skills</a>'),
    ('>Scopri altri progetti<', '>More projects<'),
    ('Vedi progetto →', 'View project →'),
    ('Stampa e packaging · ', 'Print &amp; Packaging · '),
    ('Stampa · ', 'Print · '),
    ('Progettato e sviluppato da ', 'Designed and developed by '),
    ('P. IVA 05763680286', 'VAT no. 05763680286'),
    ('<span>Padova, Italia</span>', '<span>Padua, Italy</span>'),
    (' Di Riccardo Marangon, visual designer a Padova.', ' By Riccardo Marangon, visual designer in Padua, Italy.'),
    ('>Il progetto<', '>The project<'),
    ('<dt>Cliente</dt>', '<dt>Client</dt>'),
    ('<dt>In collaborazione con</dt>', '<dt>In collaboration with</dt>'),
    ('aria-label="Galleria del progetto"', 'aria-label="Project gallery"'),
    ('"genre": "Progettazione grafica per la stampa"', '"genre": "Print design"'),
    ('"genre": "Identità visiva"', '"genre": "Visual identity"'),
]

PAGES = {}

PAGES['index'] = [
    # <head>
    ('Riccardo Marangon | Visual Designer a Padova | MangoStudio',
     'Riccardo Marangon | Visual Designer in Padua, Italy | MangoStudio'),
    ('Visual designer freelance a Padova: identità visiva e branding, motion design e video, progetti per la stampa e packaging. Scopri il portfolio di MangoStudio.',
     'Freelance visual designer based in Padua, Italy: visual identity and branding, motion design and video, print and packaging design. Explore the MangoStudio portfolio.'),
    ('"description": "Visual designer freelance con sede a Padova."',
     '"description": "Freelance visual designer based in Padua, Italy."'),
    ('"Identità visiva",', '"Visual identity",'),
    ('"name": "Università Iuav di Venezia"', '"name": "Iuav University of Venice"'),
    ('"name": "Italia"', '"name": "Italy"'),
    ('"name": "Identità visiva e branding"', '"name": "Visual identity and branding"'),
    ('"name": "Motion design e video"', '"name": "Motion design and video"'),
    ('"name": "Progettazione grafica per la stampa"', '"name": "Print design"'),

    # Header e menù
    ('data-text="Chi sono">Chi sono<', 'data-text="About">About<'),
    ('data-text="Progetti">Progetti<', 'data-text="Projects">Projects<'),
    ('data-text="Competenze">Competenze<', 'data-text="Skills">Skills<'),
    ('>Contatti</a>', '>Contact</a>'),
    ('return false;">Chi sono</a>', 'return false;">About</a>'),
    ('return false;">Progetti</a>', 'return false;">Projects</a>'),
    ('return false;">Competenze</a>', 'return false;">Skills</a>'),
    ('aria-label="Cambia tema chiaro/scuro" title="Cambia tema chiaro/scuro"',
     'aria-label="Toggle light/dark theme" title="Toggle light/dark theme"'),

    # Hero
    ('alt="Riccardo Marangon, visual designer a Padova"', 'alt="Riccardo Marangon, visual designer in Padua, Italy"'),
    ('''<span class="accent-font hover-trigger" data-img="Immagini%20Pop-up/Francobollo.webp">Riccardo Marangon</span> è un visual designer di Padova, formato all'Università Iuav di
          <span class="accent-font hover-trigger" data-img="Immagini%20Pop-up/Venezia.gif">Venezia</span>.<br>Crea progetti di <span class="accent-font">comunicazione visiva</span> che rendono brand e aziende memorabili.''',
     '''<span class="accent-font hover-trigger" data-img="Immagini%20Pop-up/Francobollo.webp">Riccardo Marangon</span> is a visual designer from Padua, trained at Iuav University of
          <span class="accent-font hover-trigger" data-img="Immagini%20Pop-up/Venezia.gif">Venice</span>.<br>He creates <span class="accent-font">visual communication</span> projects that make brands and companies memorable.'''),
    ('''"è", "un", "visual", "designer", "di", "Padova,", "formato", "all'Università", "Iuav", "di",
          "<span class='accent-font hover-trigger' data-img='Immagini%20Pop-up/Venezia.gif'>Venezia</span>.", "<br>", "Crea", "progetti", "di", "<span class='accent-font'>comunicazione visiva</span>", "che", "rendono", "brand", "e", "aziende", "memorabili."''',
     '''"is", "a", "visual", "designer", "from", "Padua,", "trained", "at", "Iuav", "University", "of",
          "<span class='accent-font hover-trigger' data-img='Immagini%20Pop-up/Venezia.gif'>Venice</span>.", "<br>", "He", "creates", "<span class='accent-font'>visual communication</span>", "projects", "that", "make", "brands", "and", "companies", "memorable."'''),
    ('Guarda i progetti<span', 'View projects<span'),
    ('alt="Ritratto di Riccardo Marangon, visual designer a Padova"',
     'alt="Portrait of Riccardo Marangon, visual designer in Padua, Italy"'),

    # Progetti
    ('>Progetti selezionati<', '>Selected work<'),
    ('>Tutti <sup', '>All <sup'),
    ('>Stampa <sup', '>Print <sup'),
    ('Stampa · ', 'Print · '),
    ('alt="Catalogo prodotto 2026/27 per Colorificio Gottardo"', 'alt="2026/27 product catalog for Colorificio Gottardo"'),
    ('alt="Brochure Lineup per Vorpa, progetto di stampa"', 'alt="Lineup brochure for Vorpa, print project"'),
    ('alt="Identità visiva Zephyn applicata in ufficio"', 'alt="Zephyn visual identity applied in an office"'),
    ('alt="Set di poster per Cajiga Inmuebles"', 'alt="Poster set for Cajiga Inmuebles"'),
    ('alt="Packaging Redbox Series per Diversitech"', 'alt="Redbox Series packaging for Diversitech"'),
    ('alt="Mockup del menu di Noch Caffè"', 'alt="Noch Caffè menu mockup"'),
    ('alt="Mockup del logo Misematch"', 'alt="Misematch logo mockup"'),
    ('alt="Schermata iniziale dell\'app Nestify su smartphone"', 'alt="Nestify app home screen on a smartphone"'),

    # Competenze
    ('>Competenze e strumenti<', '>Skills and tools<'),
    ('>Strumenti<', '>Tools<'),
    ('>Esperienze recenti<', '>Recent experience<'),
    ('>Visual Designer Freelance<', '>Freelance Visual Designer<'),
    ('>2026 - oggi<', '>2026 - present<'),
    ('Stage come Graphic Designer presso', 'Graphic Design Intern at'),
    ('Graphic Designer presso', 'Graphic Designer at'),
    ('>gen 2025 - giu 2025<', '>Jan 2025 - Jun 2025<'),
    ('>gen 2024 - lug 2024<', '>Jan 2024 - Jul 2024<'),
    ('>apr 2022 - giu 2022<', '>Apr 2022 - Jun 2022<'),
    ('>Formazione<', '>Education<'),
    ('>Università Iuav di Venezia<', '>Iuav University of Venice<'),
    ('>Laurea magistrale / Visual Design<', ">Master's degree / Visual Design<"),
    ('>Laurea triennale / Product &amp; Visual Design<', ">Bachelor's degree / Product &amp; Visual Design<"),
    ('>Voto 107/110<', '>Grade 107/110<'),
    ('>Voto 101/110<', '>Grade 101/110<'),
    ('Scarica il CV</a>', 'Download CV</a>'),

    # Contatti e footer
    ('<h2 class="s-label">Contatti</h2>', '<h2 class="s-label">Contact</h2>'),
    ('Hai un progetto<br>in mente?', 'Have a project<br>in mind?'),
    ('<span class="cl-label">Sede</span>', '<span class="cl-label">Based in</span>'),
    ('<span class="cl-value">Padova, Italia</span>', '<span class="cl-value">Padua, Italy</span>'),
    ('Riccardo Marangon · Padova, Italia · P. IVA 05763680286', 'Riccardo Marangon · Padua, Italy · VAT no. 05763680286'),
]

PAGES['ysl'] = [
    ('Yves Saint Laurent: Concept advertising', 'Yves Saint Laurent: Advertising Concept'),
    ('Concept advertising per Yves Saint Laurent: un breve video in cui il prodotto trasforma il mondo intorno a te in Parigi, da un elegante ristorante notturno alla Torre Eiffel.',
     'An advertising concept for Yves Saint Laurent: a short film in which the product turns the world around you into Paris, from an elegant restaurant at night to the Eiffel Tower.'),
    ('>Il concept<', '>The concept<'),
    ("Con questo breve video volevo trasmettere un'idea: il prodotto Yves Saint Laurent trasforma il mondo intorno a te in Parigi. L'ambientazione è un elegante ristorante parigino di notte, con sedute rosse e specchi alle pareti, fino ad arrivare alla Torre Eiffel.",
     'With this short film I wanted to convey one idea: the Yves Saint Laurent product turns the world around you into Paris. The setting is an elegant Parisian restaurant at night, with red seating and mirrored walls, leading all the way to the Eiffel Tower.'),
    ("Per questo spot ho puntato su alcuni tratti distintivi del brand: il look in bianco e nero, un gusto parigino per il ristorante e le location e un'estetica d'alta classe che guida l'intero progetto.",
     "For this spot I focused on a few of the brand's signature traits: the black-and-white look, a Parisian flair for the restaurant and locations, and a high-end aesthetic that runs through the whole project."),
    ('Progetto personale, non commissionato da Yves Saint Laurent.', 'Personal project, not commissioned by Yves Saint Laurent.'),
    ('aria-label="Video del progetto"', 'aria-label="Project video"'),
    ('aria-label="Still frame del video"', 'aria-label="Video stills"'),
    ('Still frame dello spot: la protagonista seduta in un ristorante parigino in velluto rosso',
     'Still from the spot: the lead sitting in a red velvet Parisian restaurant'),
    ('Still frame dello spot: la protagonista prende il rossetto Yves Saint Laurent dalla borsa',
     'Still from the spot: the lead takes the Yves Saint Laurent lipstick out of her bag'),
    ('Still frame dello spot: primo piano delle labbra mentre applica il rossetto',
     'Still from the spot: close-up of her lips as she applies the lipstick'),
    ('Still frame dello spot: la protagonista sulla Torre Eiffel di notte, con un fascio di luce sul volto',
     'Still from the spot: the lead on the Eiffel Tower at night, with a beam of light on her face'),
    ('Still frame dello spot: la protagonista sulla Torre Eiffel con il rossetto Yves Saint Laurent in primo piano',
     'Still from the spot: the lead on the Eiffel Tower with the Yves Saint Laurent lipstick in the foreground'),
    ('<h2>Reference</h2>', '<h2>References</h2>'),
    ('Prima delle riprese ho definito due tavole di riferimento, una per la protagonista e una per il prodotto, così da mantenere coerenti volto, styling e packaging in ogni inquadratura.',
     'Before shooting, I defined two reference sheets, one for the lead and one for the product, to keep the face, styling and packaging consistent in every shot.'),
    ('Tavola di reference della protagonista: volto, profilo, figura intera e dettagli dei gioielli',
     'Reference sheet for the lead: face, profile, full figure and jewelry details'),
    ('Tavola di reference del prodotto: il rossetto Yves Saint Laurent da diverse angolazioni e nei dettagli',
     'Product reference sheet: the Yves Saint Laurent lipstick from different angles and in detail'),
    ('<figcaption>Protagonista</figcaption>', '<figcaption>Lead</figcaption>'),
    ('<figcaption>Prodotto</figcaption>', '<figcaption>Product</figcaption>'),
]

PAGES['tabasco'] = [
    ('Tabasco: Video e Motion Design 4K', 'Tabasco: 4K Video and Motion Design'),
    ('Video in motion design 4K per Tabasco: una coppia distante, una bottiglia che cade e la scintilla che trasforma il blu freddo in ambra.',
     'A 4K motion design video for Tabasco: a distant couple, a falling bottle and the spark that turns cold blue into amber.'),
    ('>Concept e narrazione<', '>Concept and story<'),
    ('Quando appare il Tabasco, tra la coppia scocca la scintilla.',
     'When the Tabasco shows up, the spark between the couple ignites.'),
    ("Una giovane coppia è seduta sul divano a guardare la TV: distanti, freddi, senza alcuna scintilla. Poco lontano, in cucina, un gatto che passeggia su una mensola fa cadere per caso una bottiglia di Tabasco, che finisce nei loro popcorn. Ignari, ne assaggiano un morso e il calore arriva all'istante. L'atmosfera si trasforma: il ghiaccio nei bicchieri si scioglie, i capelli di lei cadono al rallentatore e la fredda palette blu si scalda in un ambra luminoso.",
     'A young couple sits on the sofa watching TV: distant, cold, without a spark. Nearby, in the kitchen, a cat walking along a shelf accidentally knocks over a bottle of Tabasco, which lands in their popcorn. Unaware, they take a bite and the heat hits instantly. The mood shifts: the ice in their glasses melts, her hair falls in slow motion and the cold blue palette warms into a glowing amber.'),
    ('Presentazione del progetto Tabasco', 'Tabasco project presentation'),
]

PAGES['apex'] = [
    ('Porsche: Video e Motion Design', 'Porsche: Video and Motion Design'),
    ('Video in motion design per Porsche: ritmo cinematografico, composizioni in movimento e animazioni ad alto impatto.',
     'A motion design video for Porsche: cinematic pacing, moving compositions and high-impact animation.'),
    ('>Concept e video<', '>Concept and video<'),
    ('Progetto di Motion Design per Porsche.', 'A motion design project for Porsche.'),
    ('Esplorazione visiva dinamica che unisce ritmo cinematografico, composizioni in movimento e animazioni ad alto impatto.',
     'A dynamic visual exploration that combines cinematic pacing, moving compositions and high-impact animation.'),
]

PAGES['gottardo'] = [
    ('Colorificio Gottardo: Catalogo prodotto 2026/27', 'Colorificio Gottardo: 2026/27 Product Catalog'),
    ('Catalogo prodotto 2026/27 per Colorificio Gottardo: un codice colore per le quattro linee, griglie rigorose e schede tecniche chiare e consultabili.',
     'The 2026/27 product catalog for Colorificio Gottardo: a color code for the four product lines, rigorous grids and clear, easy-to-read technical sheets.'),
    ("Per Colorificio Gottardo ho progettato il catalogo prodotto 2026/27. Il sistema si basa su un codice colore che identifica le quattro linee (pitture per interni, pitture per esterni, decorativi e prodotti tecnici) e accompagna il lettore dall'indice fino alle schede prodotto, dove descrizioni, icone e dati applicativi sono organizzati in una griglia rigorosa e facile da consultare.",
     'For Colorificio Gottardo I designed the 2026/27 product catalog. The system is built on a color code that identifies the four product lines (interior paints, exterior paints, decorative finishes and technical products) and guides the reader from the index to the product sheets, where descriptions, icons and application data are organized in a rigorous, easy-to-use grid.'),
    ('Copertina del catalogo prodotto 2026/27 di Colorificio Gottardo', 'Cover of the Colorificio Gottardo 2026/27 product catalog'),
    ('Apertura del catalogo Gottardo con le quattro linee di prodotto a colori', 'Opening spread of the Gottardo catalog with the four color-coded product lines'),
    ('Sezione pitture da interni del catalogo Gottardo', 'Interior paints section of the Gottardo catalog'),
    ('Schede prodotto della linea decorativi nel catalogo Gottardo', 'Product sheets for the decorative line in the Gottardo catalog'),
    ('Pagine interne del catalogo Gottardo: indice, schede tecniche e fotografie', 'Inside pages of the Gottardo catalog: index, technical sheets and photography'),
]

PAGES['line-up'] = [
    ('Lineup: Brochure e catalogo tecnico per Vorpa', 'Lineup: Brochure and Technical Catalog for Vorpa'),
    ('Brochure “Lineup” per il marchio Vorpa di Diversitech Europe: griglie, tipografia e gerarchia visiva per un catalogo tecnico chiaro.',
     "The “Lineup” brochure for Diversitech Europe's Vorpa brand: grids, typography and visual hierarchy for a clear technical catalog."),
    ("Progettata per Diversitech Europe, la brochure “Lineup” presenta le principali soluzioni di ferramenta per l'edilizia del marchio Vorpa. Progettare un catalogo tecnico richiede un approccio rigoroso e meticoloso all'architettura delle informazioni. Ho strutturato il documento multipagina con griglie precise, una tipografia chiara e una gerarchia visiva strategica, per presentare in modo fluido fissaggi per carichi pesanti, ancoranti chimici e accessori tecnici. Il risultato è un prodotto editoriale professionale e facile da consultare, che comunica con efficacia l'affidabilità dei prodotti e i dati tecnici.",
     'Designed for Diversitech Europe, the “Lineup” brochure presents the main construction hardware solutions from the Vorpa brand. Designing a technical catalog calls for a rigorous, meticulous approach to information architecture. I structured the multi-page document with precise grids, clear typography and a strategic visual hierarchy, presenting heavy-duty fixings, chemical anchors and technical accessories in a smooth flow. The result is a professional, easy-to-use editorial product that effectively communicates the reliability of the products and their technical data.'),
    ('Copertina della brochure Lineup per Vorpa', 'Cover of the Lineup brochure for Vorpa'),
    ('Pagine interne della brochure Lineup, ', 'Inside pages of the Lineup brochure, '),
    ('Quarta di copertina della brochure Lineup per Vorpa', 'Back cover of the Lineup brochure for Vorpa'),
]

PAGES['zephyn'] = [
    ('Zephyn: Identità visiva e branding', 'Zephyn: Visual Identity and Branding'),
    ('Identità visiva per Zephyn: logo, immagine coordinata e packaging per un brand ispirato a equilibrio, semplicità e armonia.',
     'Visual identity for Zephyn: logo, stationery and packaging for a brand inspired by balance, simplicity and harmony.'),
    ('Zephyn è un dispositivo non invasivo integrato negli accessori personali che, grazie alla sua tecnologia innovativa, aiuta a prevenire il dolore e ad alleviare i fastidi già presenti. Schermando passivamente le onde elettromagnetiche potenzialmente dannose per il corpo, Zephyn offre una protezione discreta e naturale. Leggero e ultrasottile, è versatile nelle applicazioni e pensato per accompagnare con naturalezza la vita di ogni giorno. Il brand incarna i valori di equilibrio, semplicità e armonia, offrendo una tecnologia invisibile che migliora il benessere senza rinunciare allo stile.',
     'Zephyn is a non-invasive device built into personal accessories that, thanks to its innovative technology, helps prevent pain and relieve existing discomfort. By passively shielding electromagnetic waves that may be harmful to the body, Zephyn offers discreet, natural protection. Light and ultra-thin, it is versatile in its applications and designed to fit naturally into everyday life. The brand embodies the values of balance, simplicity and harmony, offering invisible technology that improves well-being without sacrificing style.'),
    ('Identità visiva Zephyn applicata in ufficio', 'Zephyn visual identity applied in an office'),
    ('Logo Zephyn, versione ', 'Zephyn logo, version '),
    ('Costruzione del logo Zephyn', 'Zephyn logo construction'),
    ('Spiegazione del logo Zephyn', 'Zephyn logo rationale'),
    ('Scelta del font per Zephyn', 'Typeface selection for Zephyn'),
    ('Immagine coordinata Zephyn', 'Zephyn stationery'),
    ('Biglietto da visita Zephyn', 'Zephyn business card'),
    ('Mockup della shopper Zephyn', 'Zephyn shopping bag mockup'),
    ('Mockup del packaging Zephyn', 'Zephyn packaging mockup'),
]

PAGES['cajiga'] = [
    ('Cajiga Inmuebles: Identità visiva e branding', 'Cajiga Inmuebles: Visual Identity and Branding'),
    ('Identità visiva per Cajiga Inmuebles, personal brand di un agente immobiliare di Città del Messico specializzato in residenze storiche.',
     'Visual identity for Cajiga Inmuebles, the personal brand of a Mexico City real estate agent specializing in historic residences.'),
    ("Cajiga Inmuebles è il personal brand di Luis Cajiga, agente immobiliare di Città del Messico specializzato in residenze storiche esclusive e ristrutturate. Il brand si distingue per il servizio personalizzato, il rapporto diretto con i clienti e l'accesso a immobili non disponibili presso altre agenzie, grazie alla stretta collaborazione con uno studio di architettura e un fondo di investimento immobiliare.",
     'Cajiga Inmuebles is the personal brand of Luis Cajiga, a Mexico City real estate agent specializing in exclusive, renovated historic residences. The brand stands out for its personalized service, its direct relationship with clients and its access to properties not available through other agencies, thanks to a close collaboration with an architecture studio and a real estate investment fund.'),
    ('alt="Cartellone pubblicitario Cajiga Inmuebles"', 'alt="Cajiga Inmuebles billboard"'),
    ('alt="Biglietto da visita Cajiga Inmuebles"', 'alt="Cajiga Inmuebles business card"'),
    ('alt="Polo Cajiga Inmuebles"', 'alt="Cajiga Inmuebles polo shirt"'),
    ('alt="Set di poster Cajiga Inmuebles"', 'alt="Cajiga Inmuebles poster set"'),
    ('alt="Elmetto da cantiere Cajiga Inmuebles"', 'alt="Cajiga Inmuebles hard hat"'),
]

PAGES['experiment-1'] = [
    ('Particles: sperimentazione di motion design su forma, ritmo e movimento, tra forme astratte e composizioni strutturate.',
     'Particles: a motion design experiment on form, rhythm and movement, between abstract shapes and structured compositions.'),
    ("Particles è un'esplorazione di forma, ritmo e movimento. Il lavoro indaga il passaggio fluido tra forme astratte e composizioni strutturate, creando un viaggio visivo ipnotico che mette alla prova i confini dell'animazione digitale e dello storytelling visivo.",
     'Particles is an exploration of form, rhythm and movement. The piece investigates the fluid shift between abstract shapes and structured compositions, creating a hypnotic visual journey that pushes the boundaries of digital animation and visual storytelling.'),
]

PAGES['redbox-series'] = [
    ('Redbox Series: Packaging design e stampa', 'Redbox Series: Packaging Design and Print'),
    ('Redbox Series: studio di packaging design per Diversitech tra solidità strutturale, palette rossa e tipografia minimale.',
     'Redbox Series: a packaging design study for Diversitech combining structural strength, a red palette and minimal typography.'),
    ('La Redbox Series è uno studio di packaging design incentrato su solidità strutturale e impatto visivo. Grazie a una palette rosso acceso e a una tipografia minimale, la serie punta a creare una presenza a scaffale riconoscibile e premium, garantendo al tempo stesso praticità nella spedizione e nello stoccaggio.',
     'The Redbox Series is a packaging design study focused on structural strength and visual impact. With a bright red palette and minimal typography, the series aims to create a recognizable, premium shelf presence while remaining practical for shipping and storage.'),
    ('Packaging Redbox Series, vista ', 'Redbox Series packaging, view '),
]

PAGES['noch-caffe'] = [
    ('Noch Caffè: Identità visiva e menu design', 'Noch Caffè: Visual Identity and Menu Design'),
    ('Identità visiva, menu e contenuti social per Noch Caffè, locale in provincia di Vicenza, con illustrazioni floreali enciclopediche.',
     'Visual identity, menu and social media content for Noch Caffè, a café near Vicenza, built on encyclopedic floral illustrations.'),
    ("Noch Caffè è un locale in provincia di Vicenza che offre un'ampia selezione di cibo e bevande di alta qualità. La sua identità nasce da illustrazioni floreali tratte da una raccolta enciclopedica, che danno al brand un aspetto raffinato e senza tempo. Oltre all'identità visiva, ho realizzato anche i contenuti social del locale, tra cui fotografie e video.",
     "Noch Caffè is a café in the province of Vicenza offering a wide selection of high-quality food and drinks. Its identity is built on floral illustrations taken from an encyclopedic collection, which give the brand a refined, timeless look. Alongside the visual identity, I also created the café's social media content, including photography and video."),
    ('alt="Menu A4 Noch Caffè"', 'alt="Noch Caffè A4 menu"'),
    ('alt="Vetrina Noch Caffè"', 'alt="Noch Caffè shop window"'),
    ('alt="Shopper Noch Caffè"', 'alt="Noch Caffè shopping bag"'),
    ('alt="Mockup del menu Noch Caffè"', 'alt="Noch Caffè menu mockup"'),
    ('alt="Sottobicchieri Noch Caffè"', 'alt="Noch Caffè coasters"'),
    ("alt=\"Dettaglio dell'identità visiva Noch Caffè\"", 'alt="Detail of the Noch Caffè visual identity"'),
    ('alt="Logo Noch Caffè"', 'alt="Noch Caffè logo"'),
    ('Tavola illustrata Noch Caffè ', 'Noch Caffè illustrated plate '),
]

PAGES['misematch'] = [
    ("Misematch: Identità visiva per un'azienda di moda", 'Misematch: Visual Identity for a Fashion Company'),
    ('Identità visiva per Misematch, azienda di moda di Padova con tre marchi: un sistema coerente e flessibile, nato da zero.',
     'Visual identity for Misematch, a Padua-based fashion company with three brands: a consistent, flexible system built from scratch.'),
    ("Misematch è un'azienda di moda con sede a Padova che gestisce attualmente tre marchi, con la possibilità di crescere nel tempo. Ne ho sviluppato l'identità visiva da zero, creando un sistema capace di accogliere stili diversi restando coerente e adattabile alle varie esigenze. Il brand riflette i concetti chiave di sinergia e unità, esprimendo il legame tra estetiche diverse all'interno di un'unica identità versatile.",
     'Misematch is a fashion company based in Padua that currently runs three brands, with room to grow over time. I developed its visual identity from scratch, creating a system that can embrace different styles while staying consistent and adaptable to different needs. The brand reflects the key ideas of synergy and unity, expressing the connection between different aesthetics within a single, versatile identity.'),
    ('alt="Cartellone pubblicitario Misematch"', 'alt="Misematch billboard"'),
    ('alt="Vetrina di un negozio con il logo Misematch"', 'alt="Shop window with the Misematch logo"'),
    ('alt="Mockup del logo Misematch"', 'alt="Misematch logo mockup"'),
    ('alt="Gruccia Misematch"', 'alt="Misematch hanger"'),
    ('alt="Shopper di carta Misematch"', 'alt="Misematch paper shopping bag"'),
    ('alt="Etichetta Misematch"', 'alt="Misematch label"'),
]

PAGES['mad'] = [
    ('MAD Museum: Trailer in Motion Design', 'MAD Museum: Motion Design Trailer'),
    ('Trailer in motion design per il MAD Museum (Museum of Arts and Design), tra arte, artigianato e design. Di Riccardo Marangon con Citron e Gatti.',
     'Motion design trailer for the MAD Museum (Museum of Arts and Design), where art, craft and design meet. By Riccardo Marangon with Citron and Gatti.'),
    ("Trailer per il MAD Museum (Museum of Arts and Design). Il progetto esplora l'identità vivace e dinamica del museo attraverso la motion graphic. Il trailer indaga l'incontro tra arte, artigianato e design, dando vita al linguaggio visivo del museo con transizioni fluide e composizioni ritmiche.",
     "A trailer for the MAD Museum (Museum of Arts and Design). The project explores the museum's lively, dynamic identity through motion graphics. The trailer looks at where art, craft and design meet, bringing the museum's visual language to life with fluid transitions and rhythmic compositions."),
]
