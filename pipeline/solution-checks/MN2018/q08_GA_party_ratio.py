# GATE 2018 GA Q8: 60% male, 40% female invited; 80% attended; all females attended
invited = 100
male, female = 60, 40
attended = 80
female_att = female
male_att = attended - female_att
print("male attendees =", male_att, " female attendees =", female_att, " ratio =", male_att / female_att)
