# toner.py
# Här samlar vi alla toner som användaren kan välja mellan.
#
# Nyckeln (till vänster) är namnet på tonen, det användaren väljer.
# Värdet (till höger) är en beskrivning som skickas till AI:n i prompten,
# så att den förstår exakt hur bildtexten ska låta.
#
# Vill ni lägga till en ny ton? Lägg bara till en ny rad i samma format.

TONER = {
    "sarkastisk": "Sarkastisk och ironisk. Säg gärna motsatsen till vad du menar, med en torr och lite spydig humor.",
    "rolig": "Rolig och lekfull. Använd skämt, ordvitsar eller överdrifter som får läsaren att le.",
    "inspirerande": "Inspirerande och peppande. Få läsaren att känna sig motiverad och positiv.",
    "romantisk": "Romantisk och varm. Använd mjuka, känslosamma ord.",
    "poetisk": "Poetisk och vacker. Använd bildspråk och gärna rytm, som en kort dikt.",
    "dramatisk": "Dramatisk och överdriven, som om det vore en filmtrailer eller en stor händelse.",
    "professionell": "Professionell och saklig. Passar till exempel LinkedIn. Inga skämt.",
    "nostalgisk": "Nostalgisk och lite vemodig. Få läsaren att tänka tillbaka på gamla minnen.",
    "mystisk": "Mystisk och gåtfull. Väck nyfikenhet utan att avslöja allt.",
    "barnvänlig": "Enkel, glad och snäll. Ska passa och förstås av ett barn.",
}


# Här samlar vi alla teman som användaren kan välja mellan (valfritt).
# Temat säger vad bildtexten ska handla om eller vilket sammanhang den passar i.
# Samma format som TONER: nyckeln är namnet, värdet är instruktionen till AI:n.

TEMAN = {
    "sport": "Koppla bildtexten till sport, träning eller tävling. Använd gärna sporttermer.",
    "skola": "Koppla bildtexten till skolan, till exempel lektioner, prov, läxor eller raster.",
    "jobb": "Koppla bildtexten till jobbet, till exempel kollegor, möten, deadlines eller fikapauser.",
    "seriöst": "Håll bildtexten seriös och eftertänksam. Inga skämt, fokusera på det som är viktigt i bilden.",
}
