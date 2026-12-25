/* Authored interface messages only. Never translate journal or entity data. */
export const ENGLISH = {
  " h au compteur du poêle": " h on the stove counter",
  "Carte entièrement modifiable": "Fully editable card",
  "Ouvrir le suivi": "Open tracker",
  "Assistant de configuration": "Setup assistant",
  "1. Observer la chauffe": "1. Observe heating",
  "2. Commander le poêle (facultatif)": "2. Control the stove (optional)",
  "3. Vérifier et enregistrer": "3. Review and save",
  "Choisissez l’entité qui indique la chauffe réelle. Elle peut provenir de MQTT, Tasmota ou d’une autre intégration. Cette étape ne commande aucun appareil.":
    "Choose the entity that indicates actual heating. It may come from MQTT, Tasmota or another integration. This step does not control any device.",
  "Pour climate, utilisez hvac_action si disponible : heating signifie chauffe et idle repos. Le mode heat seul ne prouve pas une chauffe réelle.":
    "For climate, use hvac_action if available: heating means heating and idle means idle. Heat mode alone does not prove actual heating.",
  "Le switch de commande peut être différent de l’entité de chauffe. L’assistant ne l’active jamais. Les commandes depuis la carte demandent confirmation.":
    "The control switch may differ from the heating entity. The assistant never activates it. Card commands require confirmation.",
  "Enregistrer ces choix ne démarre pas le poêle. La carte existante sera mise à jour automatiquement.":
    "Saving these choices does not start the stove. The existing card will update automatically.",
  Retour: "Back",
  Suivant: "Next",
  "Étape ": "Step ",
  "Observation : ": "Observation: ",
  "Commande : ": "Control: ",
  Désactivée: "Disabled",
  "Télécharger le bilan PDF": "Download PDF report",
  "Bilan PDF téléchargé.": "PDF report downloaded.",
  "La langue s’applique après enregistrement. La carte Pellet Tracker se met à jour automatiquement.":
    "The language applies after saving. The Pellet Tracker card updates automatically.",
  "Un clic sur le poêle propose d’allumer ou d’éteindre le switch, avec confirmation. Désactivé par défaut. Associez aussi l’entité d’état pour que la flamme suive la chauffe. La carte Pellet Tracker suit automatiquement les réglages. La désactivation bloque aussi les anciennes cartes.":
    "Clicking the stove offers to turn the switch on or off, with confirmation. Disabled by default. Also associate the state entity so the flame follows heating. The Pellet Tracker card follows settings automatically. Disabling also blocks old cards.",

  "Choisir un switch": "Choose a switch",
  "Commande du poêle · facultatif": "Stove control · optional",
  "Autoriser la commande depuis l’image du poêle":
    "Allow control from the stove image",
  "Switch de commande du poêle": "Stove control switch",
  "Un clic sur le poêle propose d’allumer ou d’éteindre le switch, avec confirmation. Désactivé par défaut. Associez aussi l’entité d’état pour que la flamme suive la chauffe. Après activation ou changement de switch, remplacez la carte générée. La désactivation bloque aussi les anciennes cartes.":
    "Clicking the stove offers to turn the switch on or off, with confirmation. Disabled by default. Also associate the state entity so the flame follows heating. After enabling or changing the switch, replace the generated card. Disabling also blocks old cards.",
  "Choose a stove control switch": "Choose a stove control switch",

  " sacs utilisés": " bags used",
  "Langue du suivi": "Tracker language",
  "La langue s’applique après enregistrement. Les cartes déjà ajoutées restent dans leur langue d’origine ; remplacez-les pour changer leur langue.":
    "The language applies after saving. Existing dashboard cards keep their original language; replace them to change their language.",
  " utilisés": " used",
  '<p class="muted">Aucun mouvement enregistré.</p>':
    '<p class="muted">No stock movements recorded.</p>',
  "Chargement…": "Loading…",
  Poêle: "Stove",
  "Bêta 0.8": "Beta 0.8",
  "Suivi Granulés": "Pellet Tracker",
  "Ajoute Pellet Tracker dans Paramètres → Appareils et services → Ajouter une intégration.":
    "Add Pellet Tracker in Settings → Devices & services → Add integration.",
  "Le journal a changé. Actualise la page avant d’enregistrer.":
    "The journal has changed. Refresh before saving.",
  "La quantité doit être supérieure à zéro.":
    "Quantity must be greater than zero.",
  "Choisis une date passée ou la date du jour.": "Choose today or a past date.",
  "Cette opération n’est plus disponible. Actualise le journal.":
    "This entry is no longer available. Refresh the journal.",
  "Vérifie les nombres saisis.": "Check the numbers entered.",
  "Les nombres acceptent au maximum quatre décimales.":
    "Numbers accept up to four decimal places.",
  "Stock insuffisant au ": "Insufficient stock on ",
  ". Vérifie la quantité et les mouvements précédents.":
    ". Check the quantity and previous entries.",
  "Sacs utilisés": "Bags used",
  Réapprovisionnement: "Restock",
  Nettoyage: "Cleaning",
  "Premier allumage": "First lighting",
  "Fin de chauffe": "Heating end",
  "Correction de stock (+/-)": "Stock adjustment (+/-)",
  "Perte de sacs": "Lost bags",
  "Non renseigné": "Not provided",
  Accueil: "Home",
  Statistiques: "Statistics",
  Saisons: "Seasons",
  Historique: "History",
  Réglages: "Settings",
  "Gestion des saisons": "Season management",
  "Bilan et budget": "Report and budget",
  "Importer les opérations": "Import entries",
  Prévisualiser: "Preview",
  "Coller le contenu JSON": "Paste JSON content",
  "Coller un import JSON": "Paste a JSON import",
  "Fichier historique JSON": "JSON history file",
  "Import JSON version 1, avec identifiants stables. Les identifiants déjà présents sont ignorés. L’import est validé entièrement avant enregistrement.":
    "JSON version 1 import with stable IDs. Existing IDs are skipped. The entire import is validated before saving.",
  "Import de l’historique": "History import",
  "Importer un historique": "Import history",
  "Navigation du suivi": "Tracker navigation",
  "↻ Actualiser": "↻ Refresh",
  "Actualiser les données": "Refresh data",
  "Journal local · révision ": "Local journal · revision ",
  " · les prix manquants restent inconnus.":
    " · missing prices remain unknown.",
  Saison: "Season",
  Opération: "Entry",
  Sacs: "Bags",
  "Prix unitaire": "Unit price",
  Livraison: "Delivery",
  Remise: "Discount",
  Devise: "Currency",
  Fournisseur: "Supplier",
  Marque: "Brand",
  Commentaire: "Comment",
  Annulée: "Cancelled",
  Oui: "Yes",
  Non: "No",
  "Format JSON non reconnu.": "Unrecognised JSON format.",
  " opérations · ": " entries · ",
  " nouvelles.": " new.",
  "Fichier trop volumineux (10 Mo maximum).": "File too large (10 MB maximum).",
  " nouvelles. Vérifie le fichier avant de confirmer.":
    " new. Check the file before confirming.",
  "Ce dashboard est généré automatiquement. Choisissez un dashboard modifiable depuis l’interface.":
    "This dashboard is generated automatically. Choose a dashboard editable in the UI.",
  "Vue introuvable.": "View not found.",
  "Cette vue est générée automatiquement.":
    "This view is generated automatically.",
  "Cette carte est déjà présente dans cette vue.":
    "This card is already present in this view.",
  "Sections non reconnues.": "Unrecognised sections.",
  "Section non modifiable.": "Section cannot be edited.",
  "Section non reconnue.": "Unrecognised section.",
  "Cartes non reconnues.": "Unrecognised cards.",
  "Une vue panneau contient une seule carte. Choisissez une autre vue.":
    "A panel view contains only one card. Choose another view.",
  "Ajouter la carte Mushroom": "Add the Mushroom card",
  "Ajouter la carte": "Add card",
  Annuler: "Cancel",
  Vue: "View",
  "Tableau de bord": "Dashboard",
  "Ajoutez la carte complète du poêle, avec son image et ses capteurs, dans le tableau de bord de votre choix.":
    "Add the complete stove card, including its image and sensors, to the dashboard of your choice.",
  Aperçu: "Overview",
  " · non modifiable": " · read only",
  "Aucun dashboard modifiable disponible. Créez un tableau de bord dans Home Assistant.":
    "No editable dashboard available. Create a dashboard in Home Assistant.",
  "Chargement des vues…": "Loading views…",
  "Aucune vue modifiable dans ce dashboard. Ajoutez une vue manuelle ou choisissez un autre dashboard.":
    "No editable view in this dashboard. Add a manual view or choose another dashboard.",
  "Nouvelle section": "New section",
  "La carte entière sera ajoutée à la destination choisie. Mushroom doit être installé. Les autres cartes sont conservées.":
    "The complete card will be added to the selected destination. Mushroom must be installed. Other cards are preserved.",
  "Ajout de la carte…": "Adding card…",
  "Le dashboard a changé. Vérifiez à nouveau la vue et la section avant d’ajouter la carte.":
    "The dashboard has changed. Check the view and section again before adding the card.",
  "Carte Mushroom ajoutée au dashboard.": "Mushroom card added to dashboard.",
  "Impossible de confirmer l’ajout. Vérifiez le dashboard avant de recommencer.":
    "Unable to confirm the addition. Check the dashboard before trying again.",
  "Fermer la fenêtre": "Close window",
  "Modifier une opération": "Edit entry",
  "Ajouter une action": "Add action",
  '<label class="check wide"><input type="checkbox" name="cleaned">Enregistrer aussi un nettoyage</label>':
    '<label class="check wide"><input type="checkbox" name="cleaned">Also record a cleaning</label>',
  "Annuler la modification": "Cancel changes",
  "Quantité (sacs)": "Quantity (bags)",
  "/sac": "/bag",
  Facultatif: "Optional",
  "Remise totale": "Total discount",
  Enregistrer: "Save",
  "Sacs versés au poêle : ils sont retirés du stock.":
    "Bags poured into the stove: these are deducted from stock.",
  "Ajoutez les sacs reçus et leur prix unitaire pour suivre vos dépenses.":
    "Add the bags received and their unit price to track your spending.",
  "Enregistrez un nettoyage : le compteur d’entretien repart de zéro.":
    "Record a cleaning: the maintenance counter resets to zero.",
  "Date du premier allumage de cette saison. Le stock reste identique.":
    "Date of the first lighting this season. Stock remains unchanged.",
  "Dernier jour de chauffe : permet de calculer le bilan, sans modifier le stock.":
    "Last heating day: used for the report, without changing stock.",
  "Correction positive ou négative du stock. Précisez la raison en commentaire.":
    "Positive or negative stock adjustment. Explain the reason in the comment.",
  "Sacs abîmés ou perdus : ils sont retirés du stock, sans compter comme consommation.":
    "Damaged or lost bags: deducted from stock without counting as consumption.",
  "Une note dans l’historique, sans modifier les compteurs.":
    "A history note without changing counters.",
  "Montant : ": "Amount: ",
  "Mes seuils d’alerte": "My alert thresholds",
  "Alerte stock à partir de (sacs restants)": "Stock alert at (bags remaining)",
  "Choisissez les valeurs qui correspondent à votre réserve et à l’entretien de votre poêle.":
    "Choose values that suit your stock and stove maintenance needs.",
  "Nettoyage après (sacs utilisés)": "Clean after (bags used)",
  "L’alerte se déclenche à cette quantité ou en dessous.":
    "The alert triggers at or below this quantity.",
  "Nettoyage après (jours)": "Clean after (days)",
  "Enregistrer mes seuils": "Save my thresholds",
  "Le premier seuil d’entretien atteint déclenche l’alerte. Le critère en jours exige au moins un sac utilisé depuis le dernier nettoyage. Une valeur à 0 désactive le critère ; le seuil horaire se règle dans les options de l’intégration. Les réapprovisionnements ne comptent pas comme sacs utilisés.":
    "The first maintenance threshold reached triggers the alert. The day threshold requires at least one bag used since the last cleaning. Set a threshold to 0 to disable it; set the runtime threshold in the integration options. Restocking does not count as bags used.",
  "Dernière saisie : ": "Latest entry: ",
  "Annuler la dernière saisie": "Undo latest entry",
  " opération(s).": " operation(s).",
  '<tr><td colspan="7">Aucun achat pour cette sélection.</td></tr>':
    '<tr><td colspan="7">No purchases for this selection.</td></tr>',
  "Toutes les saisons": "All seasons",
  "Comparer les prix d’achat": "Compare purchase prices",
  "← Statistiques mensuelles": "← Monthly statistics",
  "Comparer par": "Compare by",
  "Sacs sans prix": "Bags without a price",
  "Prix moyen / sac": "Average price / bag",
  Dépenses: "Spending",
  Nom: "Name",
  "Prix moyen pondéré par le nombre de sacs, livraison et remise incluses. Les achats sans prix restent inconnus. Les prix ne constituent pas une mesure de qualité ou de rendement.":
    "Average price weighted by the number of bags, including delivery and discounts. Purchases without a price remain unknown. Prices do not measure quality or efficiency.",
  "À compléter": "To complete",
  " jours": " days",
  "Renseignez le premier allumage et la fin de chauffe pour calculer la durée et la consommation sur cette période.":
    "Enter the first lighting and heating end dates to calculate the duration and consumption for this period.",
  "Moyenne sur la période : ": "Period average: ",
  " sacs/jour. ": " bags/day. ",
  " sacs enregistrés en dehors de cette période restent comptabilisés dans la saison.":
    " bags recorded outside this period still count towards the season.",
  "Modifier la fin de chauffe": "Edit heating end",
  "Enregistrer la fin de chauffe": "Record heating end",
  " % utilisé": " % used",
  "Saison du bilan": "Report season",
  "Bilan de chauffe et budget": "Heating report and budget",
  "Durée de chauffe": "Heating duration",
  "Sacs sur la période de chauffe": "Bags during the heating period",
  "Saison comptable : ": "Accounting season: ",
  " sacs utilisés · dépenses ": " bags used · spending ",
  " · coût des sacs utilisés ": " · cost of bags used ",
  "Dernier jour de chauffe": "Last heating day",
  " Les dates de chauffe ne ferment pas le journal et ne remettent jamais le stock à zéro.":
    " Heating dates do not close the journal or reset stock.",
  "Budget facultatif · ": "Optional budget · ",
  "Exporter le bilan JSON": "Export JSON report",
  " · restant : ": " · remaining: ",
  "Laisser vide pour désactiver": "Leave blank to disable",
  "Aucun budget n’est requis. Une valeur vide le désactive pour cette saison. Le restant n’est pas calculé si les dépenses sont incomplètes. Un dépassement apparaît comme un restant négatif.":
    "A budget is optional. Leave it blank to disable it for this season. The remaining amount is not calculated if spending is incomplete. Overspending appears as a negative balance.",
  "Enregistrer le budget": "Save budget",
  "Copié dans le presse-papiers.": "Copied to clipboard.",
  "Sélectionnez le texte pour le copier manuellement.":
    "Select the text to copy it manually.",
  " sacs": " bags",
  "Dépenses de la saison": "Season spending",
  "Autonomie estimée": "Estimated autonomy",
  "En apprentissage": "Learning",
  "Dernier nettoyage": "Last cleaning",
  "À renseigner": "To be provided",
  "Le stock est bas. Pensez au prochain réapprovisionnement.":
    "Stock is low. Plan your next restock.",
  "Votre stock est à jour avec les dernières saisies.":
    "Your stock reflects the latest entries.",
  "L’autonomie apparaîtra après au moins 7 jours de recul et 3 dates de consommation récentes.":
    "The autonomy estimate appears after at least 7 days of history and 3 recent consumption dates.",
  "Recul encore limité.": "History is still limited.",
  "Estimation basée sur ": "Estimate based on ",
  " dates de saisie, sur ": " entry dates over ",
  " jours. ": " days. ",
  " Elle ne prévoit pas la météo.": " It does not predict the weather.",
  '<p class="muted">Commencez par un réapprovisionnement ou une correction du stock initial.</p>':
    '<p class="muted">Start with a restock or an initial stock adjustment.</p>',
  "Votre réserve": "Your stock",
  "sacs disponibles": "bags available",
  "Stock faible à ": "Low stock at ",
  "Modifier mes seuils": "Edit my thresholds",
  "Entretien : ": "Maintenance: ",
  " sacs ou moins": " bags or fewer",
  "Tout l’historique →": "Full history →",
  "Dernières opérations": "Recent entries",
  "Vous choisissez vos seuils. Les badges et les notifications suivent automatiquement vos réglages.":
    "Choose your own thresholds. Badges and notifications automatically follow your settings.",
  "Modifier cette date": "Edit this date",
  "Enregistrer le premier allumage": "Record first lighting",
  '<span class="badge">En cours</span>':
    '<span class="badge">In progress</span>',
  "sacs utilisés": "bags used",
  "Prix moyen d’achat : ": "Average purchase price: ",
  "Voir les statistiques →": "View statistics →",
  "Saison en cours · automatique": "Current season · automatic",
  "Du ": "From ",
  " au ": " to ",
  "La prochaine saison commencera automatiquement le ":
    "The next season will start automatically on ",
  "Une saison commence le 1er ": "A season starts on the first of ",
  "Comment se passe la bascule ?": "How does the changeover work?",
  "Aucune création manuelle nécessaire": "No manual creation needed",
  "Le stock restant est conservé. Les compteurs de la nouvelle saison démarrent à zéro et l’historique reste disponible.":
    "Remaining stock is carried over. New season counters start at zero and history stays available.",
  ". Chaque opération est rattachée à la saison de sa date, même si elle est saisie plus tard.":
    ". Each entry belongs to the season of its date, even if entered later.",
  "Le début de chauffe est distinct du début comptable de la saison. Cette date ne consomme aucun sac.":
    "The heating start is separate from the accounting season start. This date does not consume any bags.",
  "Vos saisons": "Your seasons",
  "Par mois": "Monthly",
  "Comparer les saisons": "Compare seasons",
  "Évolution du stock": "Stock history",
  "Fournisseurs et marques": "Suppliers and brands",
  " sacs sans prix": " bags without a price",
  "La saison ": "Season ",
  "Comparaison des saisons": "Season comparison",
  "Prix moyen": "Average price",
  "Coût utilisé FIFO": "FIFO usage cost",
  Nettoyages: "Cleanings",
  "Sacs achetés": "Bags purchased",
  " est en cours. Les autres lignes représentent les données enregistrées, sans présumer qu’une saison est complète. Prix moyen pondéré sur les achats dont le prix est connu.":
    " is in progress. Other rows show recorded data without assuming a season is complete. Average prices are weighted across purchases with a known price.",
  Période: "Period",
  "Même date de chaque saison": "Same date each season",
  "Saisons entières (saison actuelle en cours)":
    "Full seasons (current season in progress)",
  "Historique disponible depuis le premier inventaire enregistré. Les passages entre saisons conservent le stock.":
    "History is available from the first recorded inventory. Stock is carried over between seasons.",
  "Type de statistiques": "Statistics type",
  Rétablir: "Restore",
  Modifier: "Edit",
  '<tr><td colspan="6">Aucune opération pour ces filtres.</td></tr>':
    '<tr><td colspan="6">No entries match these filters.</td></tr>',
  "Toutes les opérations": "All entries",
  "Date, commentaire, fournisseur…": "Date, comment, supplier…",
  Rechercher: "Search",
  "Inclure les annulations": "Include cancelled entries",
  "Prix / sac": "Price / bag",
  " opérations · 25 par page": " entries · 25 per page",
  "← Précédent": "← Previous",
  Révision: "Revision",
  "Traçabilité des dernières modifications": "Recent changes audit",
  "Sauvegarde JSON": "JSON backup",
  "Suivant →": "Next →",
  "Annuler cette opération et recalculer le journal ? Elle restera dans l’audit.":
    "Cancel this entry and recalculate the journal? It will remain in the audit.",
  "Stock restant": "Remaining stock",
  "Prix moyen du sac": "Average bag price",
  "Ajouter un sac": "Add a bag",
  "Noter un nettoyage": "Record a cleaning",
  "Ajouter un sac à la consommation d’aujourd’hui ?":
    "Add one bag to today’s consumption?",
  "Enregistrer un nettoyage pour aujourd’hui ?": "Record a cleaning for today?",
  "# Aucun capteur disponible. Vérifiez que l’intégration est chargée.":
    "# No sensors available. Check that the integration is loaded.",
  " jours avec consommation depuis le dernier nettoyage":
    " days with consumption since the last cleaning",
  " ou ": " or ",
  "alerte après ": "alert after ",
  "rappel désactivé": "reminder disabled",
  "Ouvrir le dashboard →": "Open dashboard →",
  Capteurs: "Sensors",
  Alertes: "Alerts",
  "Boutons d’action": "Action buttons",
  " · indisponible": " · unavailable",
  Détails: "Details",
  "Copier ": "Copy ",
  "Copier l’identifiant": "Copy entity ID",
  '<p class="muted">Aucune entité de ce type.</p>':
    '<p class="muted">No entities of this type.</p>',
  "Copier la carte Mushroom": "Copy Mushroom card",
  "Ajouter à un dashboard": "Add to a dashboard",
  "Le visuel de poêle fourni avec l’intégration, le stock, l’autonomie, les dépenses, le nettoyage et les actions avec confirmation. Nécessite Mushroom installé depuis HACS.":
    "The bundled stove image, stock, autonomy, spending, cleaning and confirmed actions. Requires Mushroom installed from HACS.",
  "Carte Mushroom": "Mushroom card",
  "Collez ce contenu dans une carte Manuelle. Le format JSON fourni est également du YAML valide. Stock OK : plus de ":
    "Paste this content into a Manual card. The supplied JSON is also valid YAML. Stock OK: more than ",
  "Carte Mushroom YAML": "Mushroom card YAML",
  "Afficher la configuration Mushroom": "Show Mushroom configuration",
  ". Les seuils se règlent dans Réglages.":
    ". Thresholds can be changed in Settings.",
  "Les données sont disponibles sous forme d’entités Home Assistant : capteurs, alertes et boutons. Vous pouvez les utiliser dans vos cartes et automatisations, indépendamment de cette interface.":
    "Data is available as Home Assistant entities: sensors, alerts and buttons. Use them in your cards and automations independently of this interface.",
  "Votre suivi dans vos tableaux de bord": "Your tracker in your dashboards",
  "Carte dashboard YAML": "Dashboard card YAML",
  "Afficher le YAML": "Show YAML",
  "La carte inclut le stock, la consommation, les dépenses, l’autonomie, le nettoyage et le prix moyen. Les boutons demandent confirmation avant d’enregistrer une opération.":
    "The card includes stock, consumption, spending, autonomy, cleaning and average price. Buttons ask for confirmation before recording an entry.",
  "Collez ce YAML et enregistrez.": "Paste this YAML and save.",
  "Ajoutez une carte « Manuelle ».": "Add a “Manual” card.",
  "Ouvrez votre dashboard et choisissez « Modifier le tableau de bord ».":
    "Open your dashboard and choose “Edit dashboard”.",
  "Copier la carte YAML": "Copy YAML card",
  "Carte prête à ajouter": "Ready-to-add card",
  "Cartes natives · aucune carte supplémentaire à installer":
    "Native cards · no additional card to install",
  " entités pour ce poêle": " entities for this stove",
  "Quantités de sacs": "Bag quantities",
  Coûts: "Costs",
  "Prix d’achat par sac": "Purchase price per bag",
  "Saison des graphiques": "Chart season",
  "Statistiques mensuelles": "Monthly statistics",
  Mesure: "Metric",
  "Export mensuel CSV": "Monthly CSV export",
  "Non calculable": "Cannot be calculated",
  "Évolution des sacs utilisés par rapport à la saison précédente : ":
    "Change in bags used compared with the previous season: ",
  "Cumul de chaque saison arrêté au même jour et au même mois. Le 29 février est comparé au 28 février pour les années non bissextiles. Les valeurs proviennent des opérations enregistrées.":
    "Cumulative totals for each season up to the same day and month. February 29 is compared with February 28 in non-leap years. Values come from recorded entries.",
  "Comparaison à date équivalente": "Same-date comparison",
  "Coût des sacs utilisés": "Cost of bags used",
  "Arrêté au": "As of",
  "Coût utilisé": "Usage cost",
  "Prix moyen pondéré": "Weighted average price",
  "janv.": "Jan",
  "févr.": "Feb",
  mars: "Mar",
  "avr.": "Apr",
  mai: "May",
  juin: "Jun",
  "juil.": "Jul",
  août: "Aug",
  "sept.": "Sep",
  "oct.": "Oct",
  "nov.": "Nov",
  "déc.": "Dec",
  '<td colspan="5">À venir</td>': '<td colspan="5">Upcoming</td>',
  "Graphique mensuel ": "Monthly chart ",
  "Maximum : ": "Maximum: ",
  Achetés: "Purchased",
  Utilisés: "Used",
  Mois: "Month",
  "Valeurs mensuelles": "Monthly values",
  " · ? = non renseigné · · = mois à venir. Les zéros représentent l’absence d’opération enregistrée.":
    " · ? = not provided · · = future month. Zeros mean no entry has been recorded.",
  "Pas de poêle connecté": "No connected stove",
  "Stock faible (sacs)": "Low stock (bags)",
  "Autonomie courte (jours, 0 = désactivé)":
    "Low autonomy (days, 0 = disabled)",
  "Fenêtre de consommation (jours)": "Consumption window (days)",
  "Nettoyage après (sacs, 0 = désactivé)": "Clean after (bags, 0 = disabled)",
  "Nettoyage après (jours, 0 = désactivé)": "Clean after (days, 0 = disabled)",
  "Rappeler après (jours, 0 = sans rappel)":
    "Remind after (days, 0 = no reminders)",
  "Heure des rappels quotidiens": "Daily reminder hour",
  "Home Assistant uniquement": "Home Assistant only",
  "Destination indisponible - en choisir une autre":
    "Destination unavailable - choose another",
  "Dernier échec de notification : ": "Last notification failure: ",
  "Les alertes regroupées apparaissent dans Home Assistant. Une destination supplémentaire peut être choisie parmi tes services de notification et tes scripts existants. Les scripts reçoivent title, message, kind et entry_id. Devise : ":
    "Grouped alerts appear in Home Assistant. Choose an additional destination from your existing notification services and scripts. Scripts receive title, message, kind and entry_id. Currency: ",
  "Paramètres et notifications": "Settings and notifications",
  " · début de saison : 1er ": " · season starts: first of ",
  "Nom du poêle": "Stove name",
  "Stock faible : stock inférieur ou égal au seuil. Nettoyage : seuil de sacs OU seuil de jours atteint, avec au moins un sac utilisé depuis le nettoyage. Un réapprovisionnement ne déclenche pas le compteur de nettoyage. Le compteur horaire peut aussi déclencher le rappel. Configurez-le dans les options de l’intégration.":
    "Low stock: stock at or below the threshold. Cleaning: bag OR day threshold reached, with at least one bag used since cleaning. Restocking does not advance the cleaning counter. The runtime counter can also trigger a reminder. Configure it in the integration options.",
  "Entité d’état du poêle": "Stove state entity",
  "Choisissez une entité qui indique la chauffe réelle. Pour une entité climate, l’attribut hvac_action peut fournir heating/idle s’il est exposé ; le mode heat ne signifie pas forcément que le poêle chauffe. Sans association, l’image reste sans flamme et l’état est « non renseigné ». Les états absents ou non reconnus restent inconnus.":
    "Choose an entity that indicates actual heating. For a climate entity, the hvac_action attribute may provide heating/idle if available; heat mode does not necessarily mean the stove is heating. Without an association, the image has no flame and the state is unconfigured. Missing or unrecognised states remain unknown.",
  "Poêle connecté · facultatif": "Connected stove · optional",
  "Ex. hvac_action ; vide = état de l’entité":
    "E.g. hvac_action; empty = entity state",
  "Attribut à lire (facultatif)": "Attribute to read (optional)",
  "États correspondant à allumé": "States meaning on",
  "États correspondant à éteint": "States meaning off",
  "Destination supplémentaire": "Additional destination",
  "Plusieurs valeurs possibles, séparées par des virgules. Les valeurs sont exactes et sensibles à la casse. La carte suit ensuite les changements automatiquement.":
    "Multiple values may be separated by commas. Values are exact and case-sensitive. The card follows changes automatically.",
  "Notifications automatiques": "Automatic notifications",
  "Notifier aussi le retour à la normale": "Also notify recovery",
  "Nouvelle alerte après une saisie : immédiate. Rappels : à l’heure choisie, seulement après le délai configuré. Le choix d’une nouvelle destination s’applique après enregistrement des paramètres.":
    "New alert after an entry: immediate. Reminders: at the chosen hour, only after the configured delay. A new destination applies after saving settings.",
  "Enregistrer les paramètres": "Save settings",
  "Tester la notification enregistrée": "Test saved notification",
  "Boutons sur les notifications Companion : nettoyage fait, +1 sac utilisé, rappel dans 24 h":
    "Companion notification buttons: cleaning done, +1 bag used, remind in 24 h",
  "Aucune association : état du poêle non renseigné.":
    "No association: stove state is not configured.",
  "L’entité sélectionnée ne fournit pas d’état actuellement.":
    "The selected entity currently provides no state.",
  "L’attribut choisi n’est pas disponible sur cette entité.":
    "The chosen attribute is not available on this entity.",
  "Valeur actuellement lue : ": "Current value: ",
  ". À comparer aux états allumé/éteint ci-dessus.":
    ". Compare with the on/off states above.",
  "Paramètres enregistrés.": "Settings saved.",
  "Notification de test envoyée.": "Test notification sent.",
  "Stock de ": "Stock from ",
  " à ": " to ",
  " sacs (max.)": " bags (max.)",
  "Enregistrement…": "Saving…",
  "Journal enregistré.": "Journal saved.",
  "Le nom doit contenir entre 1 et 80 caractères.":
    "The name must contain between 1 and 80 characters.",
  "Renseignez des états de chauffe valides, séparés par des virgules.":
    "Enter valid heating states separated by commas.",
  "Un même état ne peut pas signifier allumé et éteint.":
    "A state cannot mean both on and off.",
  "Choisis une destination de notification disponible.":
    "Choose an available notification destination.",
  "Choisissez une entité de poêle disponible.":
    "Choose an available stove entity.",
  "La remise dépasse le montant de l’achat.":
    "The discount exceeds the purchase total.",
  "La fin de chauffe précède le premier allumage.":
    "Heating end precedes first lighting.",
  "La fin de chauffe doit appartenir à la saison choisie.":
    "Heating end must belong to the selected season.",
  "Seule la dernière saisie peut être annulée immédiatement.":
    "Only the latest entry can be undone immediately.",
  "Les frais et remises nécessitent un achat avec prix.":
    "Fees and discounts require a purchase with a price.",
  "Le nombre est hors des limites autorisées.":
    "The number is outside the supported range.",
  "Vérifiez les réglages saisis.": "Check the settings entered.",
  "Journal introuvable.": "Journal not found.",
  "Bêta 0.9": "Beta 0.9",
  "Sauvegarde et restauration": "Backup and restore",
  "Le journal est conservé indépendamment de Recorder. Avant de supprimer un poêle, téléchargez sa sauvegarde. Une copie de récupération locale est aussi conservée automatiquement lors de la suppression ou avant une restauration.":
    "The journal is stored independently of Recorder. Download a backup before removing a stove. A local recovery copy is also saved automatically when a tracker is removed or before a restore.",
  "Télécharger la sauvegarde JSON": "Download JSON backup",
  "Restaurer une sauvegarde": "Restore a backup",
  "La restauration remplace toutes les opérations de ce poêle, y compris leurs corrections et annulations. Les réglages actuels restent inchangés. Choisissez la même devise et le même mois de début de saison que la sauvegarde.":
    "Restoring replaces all operations for this stove, including corrections and voided entries. Current settings remain unchanged. Choose the same currency and season start month as the backup.",
  "Fichier de sauvegarde JSON": "JSON backup file",
  "Coller une sauvegarde JSON": "Paste a JSON backup",
  "Sauvegarde JSON à restaurer": "JSON backup to restore",
  "Vérifier la sauvegarde": "Check backup",
  "Rechercher les copies de récupération": "Find recovery copies",
  "Je confirme le remplacement du journal de ce poêle.":
    "I confirm replacing this stove’s journal.",
  "Restaurer le journal": "Restore journal",
  opérations: "operations",
  "Identifiants déjà présents": "Existing IDs",
  "Nouveaux identifiants": "New IDs",
  "Opérations actuelles absentes de la sauvegarde":
    "Current operations absent from backup",
  "Opérations annulées": "Voided operations",
  "Stock après restauration": "Stock after restore",
  "Aucune copie de récupération disponible.": "No recovery copies available.",
  "Poêle supprimé": "Deleted stove",
  "Avant restauration": "Before restore",
  "Coût partiel - certains achats ou sacs consommés n’ont pas de prix. Les montants manquants ne sont pas comptés comme zéro.":
    "Partial cost - some purchases or consumed bags have no price. Missing amounts are not counted as zero.",
  "Format de sauvegarde non reconnu.": "Invalid backup format",
  "La devise de la sauvegarde est différente de celle du suivi.":
    "Backup currency differs from this tracker",
  "Le mois de début de saison de la sauvegarde est différent de celui du suivi.":
    "Backup season month differs from this tracker",
  "La sauvegarde doit contenir de 1 à 10 000 opérations.":
    "Backup requires 1 to 10000 operations",
  "La sauvegarde dépasse 10 Mo.": "Backup exceeds 10 MB",
  "Une opération de la sauvegarde est invalide.": "Invalid backup operation",
  "Un identifiant d’opération est invalide.": "Invalid backup operation ID",
  "La sauvegarde contient des identifiants d’opération en double.":
    "Duplicate operation IDs in backup",
  "La sauvegarde a changé. Vérifiez-la à nouveau avant de restaurer.":
    "Backup changed. Preview again before restoring.",
  "Identifiant de copie de récupération invalide.": "Invalid archive ID",
  "Copie de récupération introuvable.": "Recovery archive not found",
};
