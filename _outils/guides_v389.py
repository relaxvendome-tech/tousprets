#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""guides_v389 : une page en anglais pour les résidents et visiteurs anglophones en France. Faits repris des guides français du site et des pages officielles citées."""
from gabarit_guide import guide, images, tb, ul, L, P
SP = 'https://www.service-public.gouv.fr/particuliers/actualites/A17758?lang=en'; FRA = 'https://www.service-public.gouv.fr/particuliers/actualites/A15732?lang=en'
UE = 'https://europa.eu/youreurope/citizens/travel/security-and-emergencies/emergency/faq/index_en.htm'; KIT = 'https://www.securite-civile.interieur.gouv.fr/reagir/comment-se-preparer-face-aux-risques/kit-durgence'
fr = lambda x: '<span lang="fr">%s</span>' % x
guide('emergency-numbers-france-english', rub='alerte', fil=[('tous-les-guides.html', 'Tous les guides'), ('numeros-urgence-france.html', 'Numéros d’urgence')], court='In English', emoji='☎️', langue='en',
  figure=images('Four numbers to remember', [('telephone', '112', 'any emergency, anywhere in the EU', 'ok'), ('ambulance', '15', 'medical emergency', ''), ('police', '17', 'police', ''), ('pompiers', '18', 'fire service', '')]),
  T='Emergency numbers in France: 112, 15, 17, 18 and 114', H='Emergencies in France: numbers, alerts and 72-hour kit',
  D='In English: who to call in France (112, 15, 17, 18, 114), what the siren and FR-Alert mean, useful French phrases, and the official 72-hour emergency kit.',
  KW='emergency numbers France, France emergency number in English, 112 France, 15 SAMU, 114 text, FR-Alert English, siren first Wednesday France, 72-hour emergency kit France',
  LEAD='Call 112 for any emergency in France. It is free and works everywhere in the European Union. This page explains the French numbers, the alerts and the 72-hour kit in plain English.',
  ORG=['Service Public', 'ministère de l’Intérieur', 'Union européenne'],
  DO=['Call 112, or 15 if someone’s life is in danger', 'Say where you are first, then what happened', 'Go inside and close the windows if the siren sounds', 'Listen to France Info or to the local “ici” radio station', 'Keep water, food, a torch and a radio at home for 72 hours'],
  NO=['Don’t hang up before the operator tells you to', 'Don’t fetch your children from school during an alert: they are looked after there', 'Don’t walk or drive through floodwater', 'Don’t call 112 for information'],
  SEC=[
   ('numbers', 'Which number should I call in France?', tb('French emergency numbers', ['Number', 'Who answers', 'When to call'], [
        ['112', 'European emergency number', 'Any emergency, or if you are not sure'],
        ['15', fr('SAMU') + ', medical emergencies', 'Heart attack, stroke, breathing problems, serious injury'],
        ['17', 'Police or gendarmerie', 'Violence, burglary, immediate danger'],
        ['18', fr('Pompiers') + ', the fire service', 'Fire, road accident, gas leak, rescue'],
        ['114', 'Text message, app or video call', 'If you can’t hear or speak, or if speaking would put you in danger'],
        ['196', 'Rescue at sea', 'Boat, swimmer or diver in trouble, when you are on the coast'],
        ['115', 'Emergency housing', 'Someone has nowhere to sleep tonight']])
      + P('All these calls are free. If you are not sure, dial 112: you will be put through to the right service. ' + L('numeros-urgence-france.html', 'Full list in French') + '.')),
   ('phrases', 'Will the operator speak English?', P('Not always. The European Union says that 112 is answered in the language of the country, and in English in some places. Speak slowly, give your address first and use these phrases.')
      + tb('What to say in French', ['English', 'French'], [
        ['Help!', fr('Au secours !')], ['I don’t speak French', fr('Je ne parle pas français')], ['I am at… (address, town)', fr('Je suis à… (adresse, ville)')], ['There is a fire', fr('Il y a le feu')], ['There has been an accident', fr('Il y a eu un accident')],
        ['He / she is not breathing', fr('Il / elle ne respire pas')], ['He / she is unconscious', fr('Il / elle est inconscient(e)')], ['He / she is bleeding a lot', fr('Il / elle saigne beaucoup')], ['Send an ambulance, please', fr('Envoyez une ambulance, s’il vous plaît')]])
      + P('Then say how many people are hurt and give your phone number. Stay on the line: the operator can tell you what to do while help is on its way.')),
   ('alerts', 'What do FR-Alert and the siren mean?', P('<strong>FR-Alert</strong> is a message sent to the mobile phones in a danger area, often with a loud sound. There is nothing to install and nothing to sign up for. It does not appear on a phone that is switched off or in flight mode. ' + L('fr-alert-que-faire.html', 'FR-Alert guide in French') + '.',
        'The <strong>siren</strong> goes up and down for 1 minute 41 seconds, three times, with 5 seconds of silence in between. It means serious danger. Then:')
      + ul(['go into the nearest building, close doors and windows, and switch off the ventilation;', 'listen to the radio: France Info, France Inter or your local “ici” station;', 'use your phone only for a real emergency;', 'wait for the end of the alert: one steady sound for 30 seconds.'], 'ol')
      + P('<strong>Siren at noon on a Wednesday?</strong> It is a test. It takes place around noon on the first Wednesday of the month, with a single sequence instead of three.')),
   ('kit', 'What goes in the official 72-hour kit?', P('The French State advises every household to be able to manage alone for 72 hours. The kit contains:')
      + ul(['<strong>water</strong>: 6 litres per person;', '<strong>food</strong> that needs no cooking, and a tin opener;', 'a battery or wind-up <strong>radio</strong>, a <strong>torch</strong> and spare batteries;', 'a <strong>first-aid kit</strong>, your medicines and your prescriptions;', 'a <strong>power bank</strong> for your phone;', '<strong>warm clothes</strong> and a blanket;', 'copies of your <strong>papers</strong>, spare keys and some <strong>cash</strong>.'])
      + P('If you have a baby or a pet, add what they need for three days. ' + L('kit-de-survie-72h.html', 'Detailed list in French') + ', with a free calculator for your household on the ' + L('./', 'home page') + '.')),
   ('risks', 'Weather warnings: one rule for each risk', P('Météo-France, the national weather service, uses four colours: green, yellow, orange and red. Orange means be very careful. Red means extreme danger: follow the instructions of the authorities.')
      + tb('What to do', ['Risk', 'The rule', 'Guide in French'], [
        ['Heatwave', 'Drink water often and stay somewhere cool. Call 15 if someone is confused or very hot.', L('canicule-que-faire.html', fr('Canicule'))],
        ['Flood', 'Go upstairs. 30 cm of moving water can carry a car away.', L('inondation-que-faire.html', fr('Inondation'))],
        ['Storm', 'Stay indoors. Never touch a power line on the ground.', L('tempete-que-faire.html', fr('Tempête'))],
        ['Forest fire', 'Call 18 or 112. Shelter in a solid building unless you are told to leave.', L('feu-de-foret-que-faire.html', fr('Feu de forêt'))],
        ['Severe cold, power cut', 'Never use a barbecue or a camping stove indoors: carbon monoxide kills.', L('monoxyde-de-carbone-detecteur.html', fr('Monoxyde de carbone'))]])),
   ('visitors', 'Visiting France? Prepare in five minutes', ul(['Save 112 and your embassy’s number in your phone.', 'Write the address of the place where you are staying on paper.', 'Ask your host or your hotel where the stairs, the exits and the electricity meter are.', 'Keep your medicines and prescriptions in your hand luggage.', 'If you are insured in a European Union country, carry your European Health Insurance Card.'], 'ol'))],
  FAQ=[('What is the emergency number in France?', '112 works for every emergency. You can also dial 15 for medical help, 17 for the police and 18 for the fire service. All these calls are free.'),
       ('Can I text the emergency services in France?', 'Yes, on 114. It is for people who can’t hear or speak, and for situations where speaking would put you in danger. Give your exact address first.'),
       ('Why is there a siren on the first Wednesday of the month in France?', 'It is the monthly test of the national warning system, around noon. A real alert has three sequences of 1 minute 41 seconds.'),
       ('Do I need an app to receive FR-Alert?', 'No. The message reaches the phones that are in the danger area, without an app or registration.'),
       ('How much water should I keep at home in France?', '6 litres of drinking water per person for 72 hours, which is 2 litres a day, according to the official French guide.')],
  SRC=[(SP, 'Service Public: emergency numbers (in English)'), (FRA, 'Service Public: FR-Alert (in English)'), (UE, 'European Union: 112, frequently asked questions'), (KIT, 'Ministère de l’Intérieur: kit d’urgence (in French)')],
  REL=[('numeros-urgence-france', 'Tous les numéros d’urgence en France'), ('fr-alert-que-faire', 'FR-Alert : que faire quand le téléphone sonne ?'), ('signal-alerte-sirene', 'Reconnaître la sirène d’alerte'), ('kit-de-survie-72h', 'Kit de survie 72 h : la liste complète')],
  note='General information, checked on the official pages listed above. Always follow the instructions of the authorities and the emergency services first. Tous prêts is an independent, free website: it is not a government service.')
