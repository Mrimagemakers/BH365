# Narration scripts for the six exhibit films (facts mirror the site's exhibit text).
# Each film: list of (visual, narration). Visuals: 'title', 'studio0', 'studio1', 'quote', 'end'.
FILMS = {
  'underground-railroad': {
    'num': '01', 'title': 'Underground Railroad & Celestial Navigation', 'years': 'c. 1830–1865',
    'quote': ('I was the conductor of the Underground Railroad for eight years, and I can say what most conductors can’t say — I never ran my train off the track and I never lost a passenger.',
              'Harriet Tubman, as reported at an 1896 suffrage convention'),
    'segments': [
      ('title', 'Exhibit one. The Underground Railroad and celestial navigation.'),
      ('studio0', 'The Underground Railroad was not a real train. It was a secret network of people and safe houses that helped freedom seekers escape slavery.'),
      ('studio1', 'Leaders like Harriet Tubman, and William Still in Philadelphia, organized escapes. Tubman returned to Maryland about thirteen times and guided about seventy people to freedom.'),
      ('studio0', 'Most freedom seekers had no compass. At night they followed the two pointer stars of the Big Dipper to Polaris, the North Star.'),
      ('studio1', 'After the Fugitive Slave Act of 1850, many traveled all the way to Canada.'),
      ('quote', None),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
  'garrett-morgan': {
    'num': '02', 'title': 'Garrett Morgan’s 1923 Traffic Signal', 'years': '1877–1963 • Cleveland, Ohio',
    'quote': ('Patent No. 1,475,024 — “Traffic Signal,” Garrett A. Morgan, of Cleveland, Ohio.', 'U.S. Patent Office, granted November 20, 1923'),
    'segments': [
      ('title', 'Exhibit two. Garrett Morgan’s nineteen twenty-three traffic signal.'),
      ('studio0', 'Garrett Morgan was an inventor and businessman in Cleveland, Ohio.'),
      ('studio1', 'After seeing a crash at an intersection, he designed a signal with a third position that stopped traffic in every direction before the signal changed.'),
      ('studio0', 'That all-stop position let the intersection clear, an idea similar in purpose to today’s yellow light.'),
      ('studio1', 'Morgan also invented a safety hood. In 1916 he wore it to rescue workers trapped after a tunnel explosion under Lake Erie.'),
      ('quote', 'His patent for the traffic signal was granted on November twentieth, nineteen twenty-three.'),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
  'montgomery-boycott': {
    'num': '03', 'title': 'Montgomery Bus Boycott', 'years': '1955–1956 • Montgomery, Alabama',
    'quote': ('There comes a time when people get tired of being trampled over by the iron feet of oppression.',
              'Dr. Martin Luther King Jr., Holt Street Baptist Church, December 5, 1955'),
    'segments': [
      ('title', 'Exhibit three. The Montgomery Bus Boycott.'),
      ('studio0', 'On December first, nineteen fifty-five, Rosa Parks was arrested for refusing to give up her seat on a Montgomery city bus.'),
      ('studio1', 'Black residents stopped riding the buses for three hundred eighty-one days, walking and sharing rides instead.'),
      ('studio0', 'Jo Ann Robinson and the Women’s Political Council printed thousands of flyers overnight, and the Montgomery Improvement Association ran a carpool system.'),
      ('studio1', 'In 1956, the case Browder versus Gayle, affirmed by the U.S. Supreme Court, ended segregated seating on the buses.'),
      ('quote', None),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
  'black-inventors': {
    'num': '04', 'title': 'Black Inventors Gallery', 'years': '1872–1890s • Patents & Industry',
    'quote': ('“Improvement in Lubricators for Steam-Engines.”', 'Elijah McCoy, U.S. Patent No. 129,843, July 23, 1872'),
    'segments': [
      ('title', 'Exhibit four. The Black Inventors Gallery.'),
      ('studio0', 'Elijah McCoy invented an automatic oil cup that kept steam engines oiled while they ran, so trains no longer had to stop to be oiled by hand.'),
      ('studio1', 'Lewis Latimer patented an improved way to make carbon filaments in 1882, helping light bulbs last longer and cost less.'),
      ('studio0', 'Granville T. Woods patented railway telegraph systems that let stations and moving trains send messages to each other.'),
      ('quote', 'McCoy’s first patent, granted in 1872, was titled Improvement in Lubricators for Steam Engines.'),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
  'harlem-renaissance': {
    'num': '05', 'title': 'Harlem Renaissance: Art, Literature & Music', 'years': 'c. 1918–1937 • Harlem, New York',
    'quote': ('In the very process of being transplanted, the Negro is becoming transformed.', 'Alain Locke, “The New Negro,” 1925'),
    'segments': [
      ('title', 'Exhibit five. The Harlem Renaissance.'),
      ('studio0', 'During the 1920s and 1930s, Harlem in New York City became a center for Black art and ideas.'),
      ('studio1', 'Writers like Langston Hughes, Zora Neale Hurston, Claude McKay and Countee Cullen shared stories of pride and everyday life.'),
      ('studio0', 'The Great Migration brought hundreds of thousands of Black Southerners north, and records and radio carried jazz from Harlem to the world.'),
      ('quote', None),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
  'african-civilizations': {
    'num': '06', 'title': 'Great Zimbabwe & Timbuktu: African Civilizations', 'years': 'c. 1100s–1500s',
    'quote': ('There is complete security in their country.', 'Ibn Battuta on the Mali Empire, c. 1352 (trans. H. A. R. Gibb)'),
    'segments': [
      ('title', 'Exhibit six. Great Zimbabwe and Timbuktu.'),
      ('studio0', 'Great Zimbabwe, built by ancestors of the Shona people, has huge stone walls fitted together without mortar. Eight carved soapstone birds were found there, and the bird now appears on Zimbabwe’s flag.'),
      ('studio1', 'Far to the northwest, Timbuktu in the Mali Empire became famous for its scholars and handwritten manuscripts on astronomy, medicine, law and poetry.'),
      ('studio0', 'Mansa Musa’s pilgrimage to Mecca in 1324 displayed the wealth of the Mali Empire to the world.'),
      ('quote', None),
      ('end', 'Explore this exhibit in 3D, in AR, and in VR.'),
    ]},
}
