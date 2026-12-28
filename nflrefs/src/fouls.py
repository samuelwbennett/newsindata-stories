"""How the fouls are grouped. The names are the ones in NFL play descriptions."""
PERSONAL = ['Unnecessary Roughness', 'Personal Foul', 'Face Mask', 'Face Mask (15 Yards)', 'Horse Collar Tackle', 'Lowering the Head to Initiate Contact', 'Illegal Blindside Block', 'Low Block', 'Chop Block', 'Clipping', 'Tripping', 'Roughing the Kicker', 'Leg Whip']
# calls that depend on what an official thinks he saw
JUDGMENT = ['Offensive Holding', 'Defensive Pass Interference', 'Defensive Holding', 'Illegal Contact', 'Offensive Pass Interference', 'Roughing the Passer', 'Unsportsmanlike Conduct', 'Taunting', 'Illegal Use of Hands', 'Illegal Block Above the Waist'] + PERSONAL
# fouls before or at the snap, which leave little to judge
PRESNAP = ['False Start', 'Defensive Offside', 'Neutral Zone Infraction', 'Encroachment', 'Delay of Game', 'Illegal Formation', 'Illegal Shift', 'Illegal Motion']
# the pre-snap fouls that stop the play, so nothing else can be called on it
DEAD = ['False Start', 'Delay of Game', 'Neutral Zone Infraction', 'Encroachment']
# the columns of the first chart
CHART = {'Roughing the passer': ['Roughing the Passer'], 'Unsportsmanlike conduct and taunting': ['Unsportsmanlike Conduct', 'Taunting'], 'Offensive pass interference': ['Offensive Pass Interference'], 'Illegal use of hands': ['Illegal Use of Hands'],
         'Illegal formation, shift or motion': ['Illegal Formation', 'Illegal Shift', 'Illegal Motion'], 'Offensive holding': ['Offensive Holding'], 'Defensive holding': ['Defensive Holding'], 'Personal fouls': PERSONAL, 'Delay of game': ['Delay of Game'],
         'Offside': ['Defensive Offside', 'Neutral Zone Infraction', 'Encroachment', 'Offensive Offside', 'Offside on Free Kick'], 'Defensive pass interference': ['Defensive Pass Interference'], 'False start': ['False Start']}
