/* The News in Data: "Use This Chart" box (share, download, embed, credit) + Keep Reading.
   Cards use each story's real featured chart, pulled live from the blog feed.
   PICKS sets the order and the card headline; any other published story fills in after them. */
(function(){
var BASE='https://stories.thenewsindata.com/more/';
var SITE='https://www.thenewsindata.com';
var PICKS=[
["chiefs","Sports","Penalties Help The Chiefs At Home And Hurt Them On The Road","penalties-favor-mahomes-chiefs-only-in-the-playoffs"],
["xmas","Science","30% Of The Lower 48 Is Likely To Have A White Christmas","your-odds-of-a-white-christmas"],
["opening","Culture","“Endgame” Still Has The Biggest Opening After Inflation","after-inflation-avengers-endgame-still-has-the-biggest-opening"],
["cfphome","Sports","Home Teams Are 9-3 In First-Round Playoff Games","home-teams-are-9-3-in-first-round-college-football-playoff-games"],
["mmr","Science","Fewer Than Half Know Kids Need Two MMR Doses","fewer-than-half-of-americans-know-kids-need-two-mmr-vaccine-doses"],
["laus","Business","Unemployment Fell In 24 States And D.C. Over The Past Year","unemployment-rates-fell-in-24-states-and-dc-over-the-past-year"],
["pov30","Business","80% Of The World Lives On Less Than $30 A Day","80-of-the-world-lives-on-less-than-30-a-day"],
["cure","Science","47% Think A Cancer Cure Is Likely In Their Lifetime","47-of-americans-think-a-cancer-cure-is-likely-in-their-lifetime"],
["kidtech","AI & Tech","Kids Want VR Headsets Twice As Often As Parents Plan To Give Them","parents-plan-to-give-fewer-than-half-the-vr-headsets-kids-asked-for"],
['mhgallup','Science',"Fewer Americans Rate Their Mental Health Excellent Since 2020",'31-of-americans-rate-their-mental-health-excellent-down-from-43'],
['relleft','Culture',"69% Of Black Democrats Pray Daily, Vs. 27% Of White Democrats",'69-of-black-democrats-pray-daily-vs-27-of-white-democrats'],
['suicidemap','Science',"The World’s Suicide Rate Fell 35% From 2000 To 2021",'worlds-suicide-rate-fell-35-from-2000-to-2021'],
['heat','Science',"Days Above 95°F Could Nearly Double By The 2050s",'days-above-95-could-nearly-double-across-the-lower-48-by-the-2050s'],
['suicide','Science',"Men’s Suicide Rates Are Higher Than Women’s In All 99 Countries",'mens-suicide-rate-is-nearly-four-times-womens-in-the-us'],
['yearend','Trending',"74% Say The Country Is On The Wrong Track, Up From 64%",'74-say-the-country-is-on-the-wrong-track-up-10-points-in-a-year'],
['sahm','Culture',"Lower-Income Moms Stay Home At Four Times The Upper-Income Rate",'43-of-lower-income-moms-stay-home-vs-10-of-upper-income-moms'],
['ldskids','Culture',"Latter-day Saints Average 3.1 Children; Atheists, 1.2",'latter-day-saints-average-31-children-more-than-twice-atheists-12'],
['gdp150','Business',"U.S. Income Per Person: 1.7% A Year For 150 Years",'us-income-per-person-has-grown-about-17-a-year-for-150-years'],
['mhworkers','Science',"Rich Countries Have 60x The Mental Health Workers",'rich-countries-have-60-times-as-many-mental-health-workers-per-person'],
['worldfood','Culture',"Americans Rate 16 Of 18 Countries’ Food Above Their Politics",'81-of-americans-rate-italian-food-positively-1-negatively'],
['worldpol','Trending',"Americans Give Russia’s Political System A Net Rating Of −66",'americans-give-russias-political-system-a-net-rating-of-66'],
['holidays','Culture',"Two In Three Americans Have Mixed Feelings About The Holidays",'two-in-three-americans-have-mixed-feelings-about-the-holidays'],
['techtrust','AI & Tech',"Americans Trust Tech Leaders About As Little As Elected Officials",'americans-trust-tech-leaders-about-as-little-as-elected-officials'],
['manners','Culture',"74% Say Public Manners Got Worse; 14% Say Their Own Did",'74-say-public-manners-got-worse-14-say-their-own-did'],
['weight','Science',"Women Underreport Their Weight More Than Men",'women-who-say-they-weigh-150-pounds-actually-average-155'],
['eggs','Science',"13.8 Billion Chickens Killed For Eggs",'eggs-kill-55-times-as-many-animals-as-beef-pork-and-lamb-combined'],
['storm','Science',"Live: How Much Water The L.A. Storm Could Drop",'this-storm-could-drop-up-to-3-years-of-las-tap-water-on-the-county'],
['so2','Science',"Sulfur Dioxide Is Down 94% In The U.S. And EU",'the-us-and-eu-have-cut-sulfur-dioxide-emissions-94-since-their-peaks'],
['mip','Money',"Inflation Worry Is At Its Highest Since 1982",'inflation-worry-has-tied-its-highest-level-since-1982'],
['bf','Money',"Black Friday’s $13.1 Billion Online",'black-friday-online-spending-hit-a-record-131-billion-and-shoppers-arriving-from-ai-chatbots-grew-fastest'],
['sats','AI & Tech',"1 Million Satellites, Compared With Every One Today",'spacex-can-now-launch-1-million-satellites-35-times-as-many-as-have-been-launched-since-sputnik'],
['tg5','Money',"Thanksgiving Dinner Costs Less Work Than Any Year But 2025",'thanksgiving-dinner-costs-6-more-this-year-but-only-last-years-took-less-work-to-pay-for'],
['tg4','Sports',"Thanksgiving’s 3 Hours Of NFL Game Clock Fill More Than 10 Hours",'on-thanksgiving-the-nfls-3-hours-of-game-clock-fill-more-than-10-hours-of-the-day'],
['tg1','Sports',"Thanksgiving Football: From One Game To Five",'pro-football-fell-to-one-thanksgiving-game-in-the-1950s-and-this-week-the-nfl-is-playing-five'],
['tg2','Sports',"Thanksgiving Dinner vs. Kickoff, By Time Zone",'most-americans-prefer-thanksgiving-dinner-between-noon-and-6-pm-and-an-nfl-game-is-on-for-nearly-all-of-it'],
['tg3','Sports',"Lions vs. Cowboys On Thanksgiving",'the-lions-have-lost-more-thanksgiving-games-than-they-have-won-and-the-nfl-keeps-giving-them-one'],
['native','Culture',"The Loss After 1492, Seen In Antarctic Ice",'native-americans-numbered-fewer-than-300000-in-1900-and-the-2020-census-counted-97-million'],
['vax','Science',"Fewer Americans Call Childhood Vaccines Important",'fewer-americans-call-childhood-vaccines-important-than-in-2001-and-kindergarten-measles-shots-are-at-a-record-low'],
['gta','AI & Tech',"GTA VI Set Two Internet Exchange Traffic Records",'gta-vi-set-two-internet-traffic-records-before-anyone-could-play-it'],
['intl','Sports',"The 49ers Give Up A Home Game Worth Up To $20 Million",'the-nfl-is-playing-a-record-9-games-abroad-this-season-and-the-49ers-are-giving-up-a-home-game-worth-up-to-20-million'],
['restaurants','Business',"Only 2 Of The 10 Biggest Chains Made Forbes' Favorites",'only-2-of-americas-10-biggest-restaurant-chains-made-forbes-list-of-its-100-favorites'],
['faces','Science',"A Face Photo Predicted Hospital Deaths Better Than Warning Scores",'a-smartphone-photo-of-a-patients-face-flagged-who-would-die-within-30-days-better-than-hospital-warning-scores'],
['religion','Culture',"Most Christians Will Live In Africa By 2070",'more-than-half-of-the-worlds-christians-will-live-in-sub-saharan-africa-by-2070'],
['schools','Trending',"Big Districts Voted To Close 193 Schools In The Past Year",'big-school-districts-have-voted-to-close-193-schools-in-the-past-year-as-enrollment-falls'],
['nsaout','Trending',"Seven Major U.S. Tech Outages In Six Days",'the-nsas-classified-network-is-down-the-sixth-major-us-tech-outage-in-six-days'],
['retail','Business',"Gas Station Sales Grew Four Times As Fast As Retail",'gas-stations-took-in-30-more-than-a-year-ago-in-october-while-grocery-stores-barely-grew'],
['aiworry','AI & Tech',"Concern About AI Outruns Excitement Five To One",'more-than-five-times-as-many-americans-are-more-concerned-than-excited-about-ai-up-from-about-two-to-one-in-2021'],
['stds','Science',"STIs Fell For A Third Year, Newborn Syphilis Rose For A 12th",'sti-cases-fell-for-a-third-straight-year-while-newborn-syphilis-rose-for-a-12th-to-nearly-4000-cases'],
['wfh','Business',"Working From Home Fell For A Fourth Straight Year",'remote-work-has-fallen-four-years-in-a-row-but-21-million-americans-still-work-from-home-more-than-twice-as-many-as-in-2019'],
['rent','Business',"Two In Three Miami Renters Spend 30% Or More On Rent",'two-in-three-miami-renters-spend-30-or-more-of-their-income-on-rent-a-higher-share-than-in-new-york-or-san-francisco'],
['munich','Sports',"NFL Home Teams Win 43% Abroad, 56% At Home",'nfl-home-teams-have-won-43-of-games-abroad-compared-with-56-in-their-own-stadiums'],
['cfbstop','Sports',"The Ground Stop Moved 9 Of 56 Saturday Games",'the-faa-ground-stop-moved-nine-college-football-games-one-all-the-way-to-sunday'],
['measles','Science',"U.S. Measles Cases Are Double Last Year’s",'us-measles-cases-passed-5400-in-2026-the-most-since-1991-and-four-times-the-2019-outbreak'],
['influencers','Culture',"Most Who Follow Health Influencers Have Tried Their Routines",'health-influencers-promote-something-in-38-of-their-posts-and-how-to-guides-are-the-most-common-pitch'],
['groundstop','Trending',"Only The Third Nationwide Ground Stop In FAA History",'the-faa-has-halted-every-us-departure-only-three-times-and-the-nov-13-stop-is-the-first-to-start-after-noon'],
['dating','Culture',"What Black Singles Want In A Partner",'black-singles-agree-on-most-dating-priorities-but-81-of-women-and-50-of-men-say-financial-stability-matters'],
['glp1','Science',"One In 10 U.S. Adults Took A GLP-1 Drug",'one-in-10-us-adults-took-a-glp-1-drug-in-the-past-year-and-nearly-half-of-those-with-diabetes-did'],
['dp','Trending',"Death Penalty Support Fell Below Half",'support-for-the-death-penalty-fell-to-49-the-first-reading-below-half-since-1971'],
['flock','Trending',"Georgia Has The Most Flock Cameras Per Resident",'georgia-has-80-flock-license-plate-cameras-per-100000-residents-the-most-of-any-state'],
 ['nbalead','Sports',"How Safe Is An NBA Lead?",'the-first-nba-team-to-lead-by-10-points-wins-three-games-out-of-four'],
 ['hate26','Trending',"Reported Hate Crimes Fell 8% In 2025",'reported-hate-crimes-fell-for-a-second-straight-year-and-33-states-saw-declines-in-2025'],
 ['sinking1126','Science',"Medan Is Sinking Seven Times Faster Than The Sea Rises",'medan-indonesia-sank-about-a-foot-in-nine-years-seven-times-faster-than-the-sea-is-rising'],
 ['fly26','Trending',"Flying Home For The Holidays Is Safer",'the-drive-to-the-airport-is-the-riskiest-part-of-a-holiday-flight'],
 ['luka40','Sports',"Luka’s 40.1 Points A Game, Next To Wilt’s",'luka-doncic-is-scoring-401-points-a-game-a-pace-only-wilt-chamberlain-has-topped'],
 ['canada26','Trending',"Canadians Took 25% Fewer U.S. Trips",'canadians-made-25-fewer-trips-to-the-us-this-year-than-in-2024-while-their-trips-elsewhere-rose-12'],
 ['hormuz','Business',"The Strait Of Hormuz Has Gone Dark",'ship-crossings-through-the-strait-of-hormuz-have-fallen-94-since-the-iran-war-began'],
 ['coal1126','Science',"China’s Emissions Have Been Flat Or Falling Since 2024",'chinas-emissions-have-been-flat-or-falling-since-march-2024-and-69-countries-now-emit-at-least-10-less-than-at-their-peak'],
 ['jobs1026','Business',"October’s Jobs Gain Tripled The Monthly Average",'employers-added-165000-jobs-in-october-more-than-three-times-the-monthly-average-of-the-past-year'],
 ['territories','Trending',"American Samoa Could Lose 61% Of Its People By 2100",'american-samoa-is-projected-to-lose-61-of-its-population-by-2100-the-steepest-drop-among-us-territories'],
 ['firsts','Trending',"A Night Of Firsts In The 2026 Midterms",'voters-elected-the-first-black-woman-governor-the-first-muslim-senator-and-a-record-number-of-women-governors'],
 ['trust','Trending',"Trust In National News Rose 6 Points",'trust-in-national-news-rose-6-points-in-the-past-year-to-62-still-well-below-the-76-of-2016'],
 ['friends','Culture',"Japan’s Missing Confidants",'one-in-three-japanese-adults-say-theres-no-one-they-feel-very-close-to-more-than-twice-the-us-share'],
 ['flourish','Science',"8 Of The 10 Richest Countries Rank In The Bottom Half",'in-the-worlds-largest-flourishing-study-8-of-the-10-richest-countries-rank-in-the-bottom-half'],
 ['aging','Trending',"Which Presidents Appeared To Age Fastest",'carter-clinton-and-nixon-appeared-to-age-fastest-in-office-in-a-face-models-reading-of-7000-photos'],
 ['aijobs','AI & Tech',"The Most AI-Exposed Workers Aren’t Losing Jobs Yet",'ai-already-covers-three-quarters-of-a-programmers-tasks-but-exposed-workers-arent-losing-jobs-yet'],
 ['halloween','Culture',"There Are 14% Fewer Trick-Or-Treaters Per Household Than In 2010",'there-are-14-fewer-potential-trick-or-treaters-per-household-than-in-2010'],
 ['spend','Business',"Shelter Spending Rose Three Times As Fast As Prices",'households-spent-8-more-on-shelter-in-2025-about-three-times-the-rise-in-consumer-prices'],
 ['wages','Business',"Wages Fell 0.6% After Inflation",'wages-rose-31-over-the-year-to-september-but-fell-06-after-inflation'],
 ['engage','Trending',"Midterm Interest Is At A Gallup High",'a-record-56-of-americans-say-they-have-given-quite-a-lot-of-thought-to-the-midterm'],
 ['air','Business',"American’s Card Partners Paid 4x Its Profit",'credit-card-partners-paid-american-airlines-62-billion-in-2025-four-times-its-operating-profit'],
 ['tz','Trending',"Americans Live On Two Different Dates For 21 Hours A Day",'americans-are-living-on-two-different-dates-for-21-hours-of-every-day'],
 ['agency','Trending',"Americans Rate The Park Service Highest Of 12 Agencies And ICE Lowest",'americans-rate-the-national-park-service-highest-of-12-federal-agencies-and-ice-lowest'],
 ['crime','Trending',"Serious Violent Crime Fell 25% In A Federal Survey",'americans-reported-19-fewer-property-crimes-and-25-fewer-serious-violent-crimes-to-a-federal-survey-in-2025-than-in-2024'],
 ['mmc','Culture',"One Mickey Mouse Club Cast Produced Five Major-Award Winners",'one-mickey-mouse-club-cast-produced-five-major-award-winners-and-nearly-half-its-members-never-got-a-wikipedia-page'],
 ['renew','Science',"Renewables Now Make 3.8 Times As Much Electricity As Nuclear",'renewables-now-generate-more-than-three-times-as-much-of-the-worlds-electricity-as-nuclear-power-does'],
 ['values','Culture',"Only 13% Of Americans Think Most Others Share Their Top Value",'americans-say-honesty-is-the-value-the-country-needs-most-yet-only-13-think-most-americans-share-it'],
 ['manu','Culture',"Most Songs Naming Manu Ginóbili Came Out After He Retired",'rappers-have-named-manu-ginbili-in-at-least-1489-songs-and-most-came-after-he-retired'],
 ['paygap','Business',"Women Earned 86% Of Men’s Pay, And Each Group Falls Further Behind",'women-earned-86-of-what-men-earned-in-2025-and-each-group-of-women-falls-further-behind-as-it-ages'],
 ['turnout','Trending',"Midterm Turnout Ranged From 31% To 62% By State",'midterm-turnout-in-2022-ranged-from-31-in-tennessee-to-62-in-oregon'],
 ['midterms','Trending',"The President's Party Lost House Seats In 18 Of 20 Midterms",'the-presidents-party-has-lost-house-seats-in-18-of-the-20-midterms-since-world-war-ii'],
 ['darkmoney','Trending',"Undisclosed-Donor Groups Gave 28% Of Leadership Super PAC Money",'nonprofits-that-dont-name-their-donors-supplied-28-of-the-money-behind-congresss-leadership-super-pacs'],
 ['donors','Trending',"Musk Has Outgiven The Next Three Donors Combined This Cycle",'elon-musk-has-given-369-million-this-cycle-more-than-the-next-three-donors-combined'],
 ['cash','Business','42% Of Americans Now Go A Week Without Paying Cash','42-of-americans-now-go-a-typical-week-without-paying-cash-up-from-24-in-2015'],
 ['gas','Business','Worry About Gas Prices Jumped From 43% To 74% This Year','worry-about-gas-prices-jumped-from-43-to-74-this-year-as-the-price-rose-155-a-gallon'],
 ['agents','Trending','A Fleet Of AI Agents Spent 11 Days Looking For The Zoo’s Front Door','a-fleet-of-ai-agents-spent-11-days-looking-for-the-zoos-front-door'],
 ['candy','Trending','Candy Prices Are Up 49% Since 2020','candy-prices-are-up-49-since-2020-while-overall-prices-rose-29-and-wages-28'],
 ['snow','Science','When Does Your State Usually Get Its First Snow?','winter-is-coming-when-the-first-snow-usually-falls-in-your-state'],
 ['bowling','Trending','Bowling Leagues Have Lost Nearly 9 In 10 Members Since 1980','league-bowling-has-about-one-member-today-for-every-nine-it-had-in-1980'],
 ['social','Trending','A Quarter Fewer Americans Socialize On A Typical Day Than In 2003','about-a-quarter-fewer-americans-socialize-on-an-average-day-than-in-2003-but-those-who-do-still-spend-about-two-hours'],
 ['primetime','Sports','Over Five Seasons, The Cowboys Got 22 Prime&#8209;Time Games. The Browns Got 3.','who-owns-prime-time-the-nfl-books-audiences-not-records'],
 ['hurricane','Science','2026 Tied 1905 For The Latest First Atlantic Hurricane','2026-tied-1905-for-the-latest-first-atlantic-hurricane-since-tracking-began-in-1851'],
 ['hot100','Culture','Six Of The 7 Longest&#8209;Running No.&nbsp;1 Hits Came In The Streaming Era','six-of-the-seven-songs-with-the-most-weeks-at-no-1-on-the-hot-100-came-in-the-streaming-era']
];
var CSS=[
".nid-more{margin:56px 0 8px;font-family:'Times New Roman',Times,serif}",
".nid-more .hd{font-size:28px;font-weight:700;margin:0 0 18px;padding-top:18px;border-top:3px solid #111}",
".nid-more .g{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}",
".nid-more a{display:block;text-decoration:none!important;color:#13241b!important;border:1px solid #e6e3dd;border-radius:6px;overflow:hidden;background:#fff;transition:box-shadow .15s}",
".nid-more a:hover{box-shadow:0 6px 18px rgba(0,0,0,.08)}",
".nid-more a:hover .h{text-decoration:underline}",
".nid-more .im{background:#fff;border-bottom:1px solid #eee}",
".nid-more img{display:block;width:100%;aspect-ratio:1200/630;object-fit:contain;margin:0}",
".nid-more .t{padding:10px 12px 14px}",
".nid-more .k{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#007a55}",
".nid-more .h{font-size:18px;font-weight:700;line-height:1.22;margin-top:4px}",
"@media(max-width:760px){.nid-more .g{grid-template-columns:1fr;gap:12px}.nid-more a{display:grid;grid-template-columns:44% 1fr;align-items:center}.nid-more .im{border-bottom:0;border-right:1px solid #eee;height:100%;display:flex;align-items:center}.nid-more .t{padding:8px 10px}.nid-more .k{font-size:11px}.nid-more .h{font-size:16px}}",
".nid-use{margin:44px 0 0;padding:22px;border:1px solid #d9e6df;border-radius:10px;background:#f6faf8;font-family:'Times New Roman',Times,serif;color:#13241b}",
".nid-use .top{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:center}",
".nid-use .th{display:block;width:100%;border:1px solid #e3ece7;border-radius:6px;background:#fff;margin:0}",
".nid-use .ti{font-size:24px;font-weight:700;margin:0 0 4px;line-height:1.15}",
".nid-use .sb{font-size:16px;line-height:1.4;margin:0;color:#34473c}",
".nid-use .row{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}",
".nid-use .lbl{width:100%;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#007a55;margin-top:6px}",
".nid-use a,.nid-use button{font:inherit;font-size:15px;font-weight:700;color:#13241b!important;text-decoration:none!important;background:#fff;border:1px solid #c9d6cf;border-radius:999px;padding:8px 16px;cursor:pointer;line-height:1.2}",
".nid-use a:hover,.nid-use button:hover{border-color:#13241b}",
".nid-use .pr{background:#007a55;border-color:#007a55;color:#fff!important}",
".nid-use .pr:hover{background:#00653f;border-color:#00653f}",
".nid-use .nat{display:none}",
".nid-use.can .nat{display:inline-block}",
".nid-use .cr{margin-top:14px;font-size:14px;color:#34473c;background:#fff;border:1px dashed #c9d6cf;border-radius:6px;padding:8px 12px;word-break:break-word}",
"@media(max-width:640px){.nid-use{padding:16px}.nid-use .top{grid-template-columns:1fr;gap:12px}.nid-use .ti{font-size:21px}.nid-use a,.nid-use button{font-size:14px;padding:8px 13px}}"
].join('\n');

function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');}
function plain(s){return s.replace(/&#8209;/g,'-').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&');}

/* The story's chart: its featured image (og:image), else the first image in the article. */
function chartUrl(){
  var m=document.querySelector('meta[property="og:image"]'), s=m&&m.content;
  if(!s){var i=document.querySelector('article img[data-src],article img');s=i&&(i.getAttribute('data-src')||i.src);}
  if(!s)return '';
  return s.replace(/^http:/,'https:').replace(/^\/\//,'https://').split('?')[0];
}

/* Click log for the Use This Chart box (GoatCounter events). Set GC to the site code from
   <code>.goatcounter.com; while it is empty nothing is sent. Events appear in the dashboard as
   share/<button>/<story-slug>. No cookies, and nothing about the visitor is stored here. */
var GC='';
function nidLog(path,title,ev){
  if(!GC||/bot|crawl|spider|preview/i.test(navigator.userAgent))return;
  try{var q='https://'+GC+'.goatcounter.com/count?p='+encodeURIComponent(path)+'&t='+encodeURIComponent(title||'')+
      (ev?'&e=true':'')+'&r='+encodeURIComponent(document.referrer||'')+'&s='+[screen.width,screen.height,window.devicePixelRatio||1].join(',')+'&rnd='+Math.random().toString(36).slice(2,7);
    if(navigator.sendBeacon)navigator.sendBeacon(q);else(new Image()).src=q;}catch(e){}
}
function nidKey(el){
  var c=el.classList,h=el.getAttribute('href')||'';
  return c.contains('nat')?'share-chart':c.contains('cl')?'copy-link':c.contains('dl')?'download-chart':c.contains('csv')?'download-data':
    c.contains('em')?'copy-embed':c.contains('cc')?'copy-credit':/reddit\.com/.test(h)?'reddit':/x\.com/.test(h)?'x':
    /facebook\.com/.test(h)?'facebook':/linkedin\.com/.test(h)?'linkedin':/^mailto:/.test(h)?'email':'';
}

function copy(btn,text,done){
  var reset=btn.textContent;
  (navigator.clipboard?navigator.clipboard.writeText(text):Promise.reject()).then(function(){btn.textContent=done;},function(){prompt('Copy this',text);});
  setTimeout(function(){btn.textContent=reset;},2200);
}

function useBox(){
  var url=SITE+location.pathname.replace(/\/$/,''), t=document.title.split(' — ')[0];
  var slug=location.pathname.replace(/\/$/,'').split('/').pop();
  var img=chartUrl(), big=img?img+'?format=2500w':'', thumb=img?img+'?format=500w':'';
  var u=encodeURIComponent(url), tt=encodeURIComponent(t);
  var credit='Chart: Samuel W. Bennett, The News in Data ('+url.replace('https://www.','')+')';
  var embed='<figure style="margin:0"><a href="'+url+'"><img src="'+(img?img+'?format=1500w':'')+'" alt="'+esc(t)+'" style="max-width:100%;height:auto"></a>'+
            '<figcaption>Chart: <a href="'+url+'">The News in Data</a></figcaption></figure>';
  var d=document.createElement('div'); d.className='nid-use';
  d.innerHTML=
   '<div class="top">'+(img?'<img class="th" src="'+thumb+'" alt="" loading="lazy">':'<span></span>')+
   '<div><p class="ti">Use This Chart</p><p class="sb">Free to share, post or republish. Just credit The News in Data and link back to this story.</p></div></div>'+
   '<div class="row"><span class="lbl">Share it</span>'+
    '<button class="nat pr" type="button">Share chart</button>'+
    '<a target="_blank" rel="noopener" href="https://www.reddit.com/submit?url='+u+'&title='+tt+'">Reddit</a>'+
    '<a target="_blank" rel="noopener" href="https://x.com/intent/post?url='+u+'&text='+tt+'">X</a>'+
    '<a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u='+u+'">Facebook</a>'+
    '<a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url='+u+'">LinkedIn</a>'+
    '<a href="mailto:?subject='+tt+'&body='+encodeURIComponent(t+'\n\n'+url)+'">Email</a>'+
    '<button class="cl" type="button">Copy link</button></div>'+
   '<div class="row"><span class="lbl">Use it</span>'+
    (img?'<button class="dl" type="button">Download chart</button>':'')+
    '<a class="csv" style="display:none" href="'+BASE.replace('/more/','/data/')+slug+'.csv" download>Download data (CSV)</a>'+
    (img?'<button class="em" type="button">Copy embed code</button>':'')+
    '<button class="cc" type="button">Copy credit line</button></div>'+
   '<div class="cr">'+esc(credit)+'</div>';

  d.addEventListener('click',function(ev){var el=ev.target.closest?ev.target.closest('a,button'):null;if(!el)return;var k=nidKey(el);if(k)nidLog('share/'+k+'/'+slug,k+': '+t,true);},true);
  d.querySelector('.cl').onclick=function(){copy(this,url,'Link copied');};
  d.querySelector('.cc').onclick=function(){copy(this,credit,'Credit copied');};
  var em=d.querySelector('.em'); if(em)em.onclick=function(){copy(this,embed,'Embed copied');};

  var blob=null;
  /* The CDN may answer with WebP; convert anything that isn't PNG/JPEG to PNG so it opens and posts everywhere. */
  function toPng(b){
    if(/png|jpe?g/.test(b.type)||!window.createImageBitmap)return Promise.resolve(b);
    return createImageBitmap(b).then(function(bm){var c=document.createElement('canvas');c.width=bm.width;c.height=bm.height;
      c.getContext('2d').drawImage(bm,0,0);return new Promise(function(res){c.toBlob(function(p){res(p||b);},'image/png');});});
  }
  function getBlob(){return blob?Promise.resolve(blob):fetch(big).then(function(r){if(!r.ok)throw 0;return r.blob();}).then(toPng).then(function(b){blob=b;return b;});}
  function ext(b){return /jpe?g/.test(b.type)?'.jpg':'.png';}
  var dl=d.querySelector('.dl');
  if(dl)dl.onclick=function(){var b0=this;b0.textContent='Preparing…';
    getBlob().then(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='the-news-in-data-'+slug+ext(b);
      document.body.appendChild(a);a.click();a.remove();b0.textContent='Downloaded';},function(){window.open(big,'_blank');b0.textContent='Download chart';})
    .then(function(){setTimeout(function(){b0.textContent='Download chart';},2200);});};

  /* Phones: share the chart image itself (Instagram, Messages, WhatsApp), with the link. */
  if(navigator.share){d.classList.add('can');
    d.querySelector('.nat').onclick=function(){
      getBlob().then(function(b){var f=new File([b],'the-news-in-data-'+slug+ext(b),{type:b.type});
        var data={title:t,text:t+' '+url,files:[f]};
        if(navigator.canShare&&navigator.canShare(data))return navigator.share(data);
        return navigator.share({title:t,url:url});
      },function(){return navigator.share({title:t,url:url});}).catch(function(){});};}

  /* Show the data button only when a CSV has been published for this story. */
  var csv=d.querySelector('.csv');
  fetch(csv.href,{method:'HEAD'}).then(function(r){if(r.ok)csv.style.display='';}).catch(function(){});
  return d;
}

function cards(el,feed){
  var here=location.pathname.replace(/\/$/,'');
  var n=parseInt(el.getAttribute('data-count')||'6',10);
  var bySlug={}; (feed||[]).forEach(function(i){bySlug[i.urlId]=i;});
  var list=PICKS.map(function(p){var f=bySlug[p[3]];
    return {slug:p[3],kick:p[1],head:p[2],img:f&&f.assetUrl?f.assetUrl+'?format=750w':BASE+'icon-'+p[0]+'.png',live:!feed||!!f};});
  (feed||[]).forEach(function(i){
    if(!i.assetUrl||PICKS.some(function(p){return p[3]===i.urlId;}))return;
    list.push({slug:i.urlId,kick:(i.categories&&i.categories[0])||'Stories',head:esc(i.title),img:i.assetUrl+'?format=750w',live:true});
  });
  list=list.filter(function(s){return s.live&&here.indexOf(s.slug)===-1;}).slice(0,n);
  var h='<div class="hd">Keep Reading</div><div class="g">';
  list.forEach(function(s){
    h+='<a href="/stories/'+s.slug+'"><div class="im"><img src="'+s.img+'" alt="Chart: '+esc(plain(s.head))+'" loading="lazy"></div><div class="t"><div class="k">'+esc(s.kick)+'</div><div class="h">'+s.head+'</div></div></a>';
  });
  el.innerHTML=h+'</div>';
}

/* Title sync: related cards inside post bodies take each story's current title from stories.json,
   so a retitled story reads the same everywhere without re-pasting every post. Slugs never change. */
(function(){
  var rel=[].slice.call(document.querySelectorAll('.nid-rel a[href*="/stories/"]'));
  if(!rel.length)return;
  fetch(BASE+'stories.json?d='+new Date().toISOString().slice(0,13)).then(function(r){return r.json();}).then(function(j){
    var t={};(j.stories||[]).forEach(function(s){t[s.slug]=s.title;});
    rel.forEach(function(a){var s=(a.getAttribute('href')||'').replace(/\/$/,'').split('/').pop(),el=a.querySelector('.nid-rel-t');
      if(el&&t[s])el.textContent=t[s];});
  }).catch(function(){});
})();

if(!document.getElementById('nid-more-css')){var st=document.createElement('style');st.id='nid-more-css';st.textContent=CSS;document.head.appendChild(st);}
var all=[].slice.call(document.querySelectorAll('.nid-more[data-auto]'));
/* Site-wide injection (data-inject) yields to a block placed in the article itself. */
if(all.some(function(e){return !e.hasAttribute('data-inject');})){
  all.filter(function(e){return e.hasAttribute('data-inject');}).forEach(function(e){e.parentNode.removeChild(e);});
} else if(all.length>1){ all.slice(1).forEach(function(e){e.parentNode.removeChild(e);}); }
var els=[].slice.call(document.querySelectorAll('.nid-more[data-auto]')).filter(function(e){return !e.getAttribute('data-done');});
if(!els.length)return;
els.forEach(function(e){e.setAttribute('data-done','1');
  if(e.getAttribute('data-share')!=='0')e.parentNode.insertBefore(useBox(),e);});
fetch('/stories?format=json',{credentials:'same-origin'}).then(function(r){return r.json();})
 .then(function(j){els.forEach(function(e){cards(e,j.items||[]);});})
 .catch(function(){els.forEach(function(e){cards(e,null);});});
})();
