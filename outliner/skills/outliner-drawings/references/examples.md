# Examples to start from

Each was drawn and looked at, light and dark. The first line of each says what was asked and the style.

## Sketch the sign-in screens for my app idea

```outliner-drawing style=sketch
const G = '#4A4A4A', B = '#1F6FB2', phone = (x, title) => { rect(x, 80, 200, 370, {stroke: G}); text(title, x + 100, 40, {size: 20, align: 'center'}); };
const button = (x, y, s) => { rect(x, y, 160, 42, {stroke: B, width: 3}); text(s, x + 80, y + 21, {size: 16, align: 'center', middle: true, color: B}); };
phone(24, '1. Welcome'); circle(124, 190, 40, {stroke: G}); text('logo', 124, 190, {size: 16, align: 'center', middle: true}); text('Walk more,\ntogether', 124, 254, {size: 18, align: 'center'}); button(44, 376, 'Get started');
phone(284, '2. Your email'); text('Your email', 304, 124, {size: 16}); rect(304, 158, 160, 42, {stroke: G}); text('We send you\na code.', 304, 216, {size: 16}); button(304, 376, 'Send the code');
phone(544, '3. The code'); text('Six digits', 564, 124, {size: 16}); d3.range(6).forEach(i => rect(564 + i * 27, 158, 22, 36, {stroke: G})); text('No code? Ask\nfor another.', 564, 216, {size: 16}); button(564, 376, 'Sign in');
arrow(230, 397, 278, 397, {stroke: B, width: 3}); arrow(490, 397, 538, 397, {stroke: B, width: 3});
```

## A birthday picture for Leo, he turns five

```outliner-drawing style=crayon
handwriting('Happy birthday Leo', 122, 20, {size: 42, stroke: '#1F6FB2', width: 5});
const cream = '#F2C1CF', cake = '#C98A45';
rect(234, 260, 300, 70, {fill: cream, stroke: '#A83E52'}); rect(194, 338, 380, 90, {fill: cake, stroke: '#7A4A1E'});
d3.range(5).forEach(i => { const x = 272 + i * 56; rect(x - 6, 202, 12, 52, {fill: ['#2F7D4F', '#C2571A', '#1F6FB2', '#E0A100', '#A83E52'][i]});
  path(`M${x} 160C${x + 14} 178 ${x + 9} 194 ${x} 194C${x - 9} 194 ${x - 14} 178 ${x} 160Z`, {fill: '#F2B21B'}); });
line(150, 440, 618, 440, {stroke: '#4A4A4A', width: 5});
[[92, 180, '#C2571A'], [676, 200, '#2F7D4F']].forEach(([x, y, c]) => { ellipse(x - 38, y - 46, 76, 92, {fill: c}); path(`M${x} ${y + 48}C${x - 16} ${y + 90} ${x + 16} ${y + 130} ${x} ${y + 180}`, {stroke: '#4A4A4A', width: 3}); });
```

## Where did my money go in November

```outliner-drawing style=crayon
const spent = [['Rent', 1200, '#1F6FB2'], ['Food', 540, '#C2571A'], ['Travel', 310, '#2F7D4F'], ['Fun', 180, '#E0A100'], ['Other', 120, '#8A8580']], total = d3.sum(spent, d => d[1]);
text('November: $' + d3.format(',')(total), 24, 16, {size: 28, bold: true}); text('About half of it was rent.', 24, 56, {size: 16});
d3.pie().sort(null)(spent.map(d => d[1])).forEach((s, i) => { const p = [[220, 250], ...d3.range(s.startAngle, s.endAngle, .04).concat(s.endAngle).map(a => [220 + 140 * Math.sin(a), 250 - 140 * Math.cos(a)])];
  path('M' + p.map(q => q.join(' ')).join('L') + 'Z', {fill: spent[i][2]}); });
spent.forEach(([name, n, fill], i) => { const y = 130 + i * 52; rect(430, y, 28, 28, {fill}); text(name, 474, y + 14, {size: 18, middle: true}); text('$' + d3.format(',')(n), 720, y + 14, {size: 18, middle: true, align: 'right'}); });
```

## A page to plan my day by hand

```outliner-drawing style=clean
text('Today', 24, 16, {size: 30, bold: true});
const K = '#4A4A4A';
text('Three things that matter', 24, 72, {size: 18, bold: true});
[0, 1, 2].forEach(i => { rect(24, 108 + i * 48, 28, 28, {stroke: K, radius: 6}); line(66, 136 + i * 48, 370, 136 + i * 48, {stroke: '#C9C4BC', width: 1.5}); });
text('My day', 410, 72, {size: 18, bold: true});
d3.range(8, 19).forEach((h, i) => { text(h + ':00', 410, 108 + i * 34, {size: 14}); line(466, 126 + i * 34, 744, 126 + i * 34, {stroke: '#C9C4BC', width: 1.5}); });
text('How I felt', 24, 276, {size: 18, bold: true});
[['#F7CDB8', 'M-12 12Q0 0 12 12'], ['#FFF3C4', 'M-12 8H12'], ['#CDE8CF', 'M-12 4Q0 18 12 4']].forEach(([fill, mouth], i) => { const x = 60 + i * 90;
  circle(x, 346, 32, {fill, stroke: K}); circle(x - 11, 337, 3, {fill: K}); circle(x + 11, 337, 3, {fill: K}); path(mouth.replace(/^M(-?\d+) (\d+)/, (m, a, b) => `M${x + +a} ${350 + +b}`).replace('Q0 0 12 12', `Q${x} 350 ${x + 12} 362`).replace('H12', `H${x + 12}`).replace('Q0 18 12 4', `Q${x} 368 ${x + 12} 354`), {stroke: K, width: 3}); });
```

## Help me decide, rent or buy

```outliner-drawing style=clean
text('Rent or buy?', 24, 16, {size: 28, bold: true});
const K = '#4A4A4A', ask = {fill: '#FFF3C4', stroke: K, radius: 12, size: 16}, end = {stroke: K, radius: 24, size: 18};
rect(264, 76, 240, 56, {...ask, text: 'Staying over 5 years?'}); rect(456, 196, 240, 56, {...ask, text: 'Have 20% saved?'});
rect(96, 196, 160, 56, {...end, fill: '#CFE6F7', text: 'Rent'}); rect(356, 326, 180, 56, {...end, fill: '#F7CDB8', text: 'Save first'}); rect(580, 326, 160, 56, {...end, fill: '#CDE8CF', text: 'Buy'});
arrow(330, 134, 190, 194, {width: 3}); arrow(440, 134, 566, 194, {width: 3}); arrow(540, 254, 456, 324, {width: 3}); arrow(620, 254, 654, 324, {width: 3});
text('No', 214, 140, {size: 16, bold: true}); text('Yes', 516, 146, {size: 16, bold: true}); text('No', 456, 268, {size: 16, bold: true}); text('Yes', 650, 272, {size: 16, bold: true});
```

## A little map from the station to our house for my guests

```outliner-drawing style=clean
text('From the station to us', 24, 16, {size: 28, bold: true}); text('A 9 minute walk', 24, 54, {size: 18});
const road = '#B9B4AC', way = '#C2571A';
[[60, 390, 700, 390], [250, 120, 250, 440], [560, 120, 560, 440], [60, 200, 700, 200]].forEach(p => line(...p, {stroke: road, width: 16}));
rect(290, 236, 230, 116, {fill: '#CFE6B8', stroke: '#2F7D4F', radius: 14}); text('Park', 405, 294, {size: 20, align: 'center', middle: true});
line(110, 390, 250, 390, {stroke: way, width: 5}); line(250, 390, 250, 200, {stroke: way, width: 5}); line(250, 200, 560, 200, {stroke: way, width: 5}); arrow(560, 200, 560, 144, {stroke: way, width: 5});
rect(40, 412, 140, 48, {fill: '#1F6FB2'}); text('Station', 110, 436, {size: 18, color: '#FFFFFF', align: 'center', middle: true, bold: true});
rect(490, 88, 140, 48, {fill: '#C2571A'}); text('Our house', 560, 112, {size: 18, color: '#FFFFFF', align: 'center', middle: true, bold: true});
[['1', 'Left at the bakery', 272, 402], ['2', 'Right at the church', 272, 162], ['3', 'Left after the park', 582, 212]].forEach(([n, s, x, y]) => text(n + '. ' + s, x, y, {size: 16}));
```

## Draw our family tree

```outliner-drawing style=ink
text('Our family', 384, 16, {size: 28, bold: true, align: 'center'});
const root = d3.hierarchy({name: 'Maria', kids: [{name: 'Paul', kids: [{name: 'Emma'}, {name: 'Leo'}]}, {name: 'Sofia', kids: [{name: 'Nina'}]}, {name: 'Tom'}]}, d => d.kids);
d3.tree().nodeSize([140, 130]).separation(() => 1)(root);
const mid = (d3.min(root, d => d.x) + d3.max(root, d => d.x)) / 2, X = d => 384 + d.x - mid, Y = d => 80 + d.y;
root.links().forEach(({source: a, target: b}) => { const my = (Y(a) + 46 + Y(b)) / 2; path(`M${X(a)} ${Y(a) + 46}V${my}H${X(b)}V${Y(b)}`, {stroke: '#4A4A4A', width: 3}); });
root.each(d => rect(X(d) - 56, Y(d), 112, 46, {fill: ['#F6D8A8', '#BFE0CC', '#CFE6F7'][d.depth], stroke: '#4A4A4A', text: d.data.name, size: 18}));
```

## Plan my vegetable bed, 3 by 1.5 meters

```outliner-drawing style=watercolor
handwriting('The vegetable bed', 24, 16, {size: 34, stroke: '#2F7D4F', width: 3.4});
const beds = [['Tomatoes', 'plant in May', '#F3B9A6', 0, 0, 2], ['Basil', 'plant in May', '#CFE6B8', 2, 0, 1], ['Carrots', 'sow in April', '#F8D6A2', 0, 1, 1], ['Lettuce', 'sow in March', '#DCEBB4', 1, 1, 1], ['Beans', 'sow in June', '#BFE0CC', 2, 1, 1]];
beds.forEach(([name, when, fill, col, row, wide]) => { const x = 74 + col * 220, y = 100 + row * 160, w = wide * 220 - 14;
  rect(x, y, w, 146, {fill, stroke: '#6B5B45'}); text(name, x + w / 2, y + 40, {size: 22, align: 'center'}); text(when, x + w / 2, y + 80, {size: 16, align: 'center'}); });
arrow(74, 434, 720, 434, {stroke: '#4A4A4A'}); arrow(720, 434, 74, 434, {stroke: '#4A4A4A'}); text('3 meters', 397, 444, {size: 16, align: 'center'});
text('North', 24, 72, {size: 16}); arrow(42, 150, 42, 104, {stroke: '#4A4A4A'});
```

## A habit tracker for January I can color in

```outliner-drawing style=clean
text('January', 24, 16, {size: 30, bold: true}); text('Color a day when you did it.', 24, 58, {size: 16});
const habits = ['Read', 'Walk', 'Water', 'Sleep by 23:00'];
[0, 1].forEach(half => { const y0 = 100 + half * 190, first = half * 16 + 1;
  d3.range(half ? 15 : 16).forEach(i => text(String(first + i), 172 + i * 36, y0, {size: 13, align: 'center'}));
  habits.forEach((h, r) => { text(h, 24, y0 + 28 + r * 36, {size: 16});
    d3.range(half ? 15 : 16).forEach(i => rect(158 + i * 36, y0 + 24 + r * 36, 28, 28, {stroke: '#4A4A4A', radius: 6})); }); });
```

## Explain with a picture how a heat pump heats a house

```outliner-drawing style=clean
text('How a heat pump works', 24, 16, {size: 28, bold: true});
const G = '#4A4A4A', HOT = '#C2571A', COLD = '#1F6FB2';
rect(24, 110, 190, 180, {fill: '#E3F0FB', stroke: COLD, radius: 16});
rect(554, 110, 190, 180, {fill: '#FCE8DC', stroke: HOT, radius: 16});
text('Outside', 119, 128, {size: 20, bold: true, align: 'center'}); text('Even cold air\nholds some heat', 119, 180, {size: 16, align: 'center'});
text('Inside', 649, 128, {size: 20, bold: true, align: 'center'}); text('The radiators\nget warm', 649, 180, {size: 16, align: 'center'});
circle(384, 130, 42, {fill: '#FFFFFF', stroke: G}); text('Squeeze', 384, 130, {size: 16, align: 'center', middle: true});
circle(384, 270, 42, {fill: '#FFFFFF', stroke: G}); text('Let go', 384, 270, {size: 16, align: 'center', middle: true});
arrow(220, 150, 338, 134, {stroke: COLD, width: 4}); arrow(430, 134, 548, 150, {stroke: HOT, width: 5});
arrow(548, 250, 430, 266, {stroke: HOT, width: 4}); arrow(338, 266, 220, 250, {stroke: COLD, width: 5});
text('1', 279, 112, {size: 18, bold: true, align: 'center'}); text('2', 489, 112, {size: 18, bold: true, align: 'center'});
text('3', 489, 270, {size: 18, bold: true, align: 'center'}); text('4', 279, 270, {size: 18, bold: true, align: 'center'});
text('Squeezing the gas makes it hot. Letting it go makes it cold again.', 384, 336, {size: 16, align: 'center'});
```

## A packing list with little pictures for our weekend by the sea

```outliner-drawing style=crayon
text('Pack for the sea', 24, 16, {size: 28});
const things = [['suitcase', 'One suitcase', '#1F6FB2'], ['t shirt', '3 T-shirts', '#C2571A'], ['shorts', '2 shorts', '#2F7D4F'], ['sweater', '1 sweater', '#A83E52'], ['hat', 'Sun hats', '#B07A00'], ['toothbrush', 'Toothbrushes', '#1F6FB2'], ['book', 'Something to read', '#A83E52'], ['camera', 'The camera', '#4A4A4A']];
things.forEach(([name, words, stroke], i) => { const x = 24 + (i % 4) * 184, y = 90 + Math.floor(i / 4) * 170;
  doodle(name, x + 46, y, {size: 76, stroke}); text(words, x + 84, y + 100, {size: 16, align: 'center'}); });
```

## Chart my weight since October

```outliner-drawing style=clean
const kg = [['2026-10-04', 84.2], ['2026-10-18', 83.6], ['2026-11-01', 83.1], ['2026-11-15', 83.3], ['2026-11-29', 82.2], ['2026-12-13', 81.7], ['2026-12-27', 81.1]].map(([d, v]) => ({day: new Date(d), v}));
text('3.1 kg less since October', 24, 16, {size: 28, bold: true}); text('Weight in kilograms, every second Sunday', 24, 54, {size: 16});
svg(Plot.plot({width: 720, height: 320, marginLeft: 48, marginRight: 60, marginTop: 24, marginBottom: 36, style: {fontSize: 16},
  x: {ticks: 'month', tickFormat: d => ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.getUTCMonth()], label: null, type: 'utc', domain: [new Date('2026-10-01'), new Date('2026-12-31')]}, y: {domain: [80, 85], ticks: 5, label: null, grid: true},
  marks: [Plot.line(kg, {x: 'day', y: 'v', stroke: '#1F6FB2', strokeWidth: 4}), Plot.dot(kg, {x: 'day', y: 'v', r: 5, fill: '#1F6FB2'}),
    Plot.text([kg[0], kg.at(-1)], {x: 'day', y: 'v', text: d => String(d.v), dy: -20, fontSize: 18})]}), {x: 24, y: 84});
```

## Draw a bookshelf of what I read this year, thicker for longer books

```outliner-drawing style=ink
const books = [['Dune', 688, '#C2571A'], ['Emma', 474, '#A83E52'], ['Beloved', 324, '#2F7D4F'], ['Circe', 393, '#1F6FB2'], ['Piranesi', 272, '#8A5A2B'], ['Middlemarch', 880, '#4A4A4A']];
text('Read in 2026', 24, 14, {size: 30}); text('6 books, ' + d3.format(',')(d3.sum(books, b => b[1])) + ' pages', 24, 58, {size: 18});
let x = 40; books.forEach(([name, pages, stroke], i) => { const w = 30 + pages / 6.4, h = 200 + (i * 37) % 60, y = 370 - h;
  rect(x, y, w, h, {stroke, width: 3.4}); line(x + 8, y + 22, x + w - 8, y + 22, {stroke}); line(x + 8, y + h - 22, x + w - 8, y + h - 22, {stroke});
  text(name, x + w / 2, y + h / 2 - 12, {size: 16, align: 'center', middle: true, color: stroke}); text(pages, x + w / 2, y + h / 2 + 24, {size: 16, align: 'center', middle: true}); x += w + 8; });
line(24, 374, 744, 374, {stroke: '#4A4A4A', width: 5});
```

## Draw the pancake recipe so my kid can follow it

```outliner-drawing style=crayon
text('Pancakes', 24, 16, {size: 32, bold: true});
text('Makes 8. Takes 20 minutes.', 24, 60, {size: 16});
const steps = [['1. Mix', '200 g flour', '2 eggs', '300 ml milk'], ['2. Wait', 'Let it rest', '10 minutes', ''], ['3. Fry', 'Medium heat', '2 minutes a side', ''], ['4. Eat', 'Honey', 'or berries', '']];
const colors = ['#FBE3A6', '#CFE6F7', '#F7CDB8', '#CDE8CF'];
steps.forEach(([name, ...lines], i) => {
  const x = 24 + (i % 2) * 366, y = 100 + Math.floor(i / 2) * 176;
  rect(x, y, 350, 160, {fill: colors[i], stroke: '#4A4A4A', radius: 14});
  text(name, x + 20, y + 16, {size: 22, bold: true});
  lines.filter(Boolean).forEach((l, k) => text(l, x + 20, y + 56 + k * 30, {size: 18}));
});
// a small picture in each box's empty right side
ellipse(270, 180, 80, 50, {fill: '#FFFFFF', stroke: '#4A4A4A'}); ellipse(296, 192, 26, 24, {fill: '#F2B705'});
circle(676, 190, 36, {fill: '#FFFFFF', stroke: '#4A4A4A'}); line(676, 190, 676, 166, {width: 4}); line(676, 190, 694, 198, {width: 4});
ellipse(250, 366, 84, 40, {fill: '#C98A45', stroke: '#4A4A4A'}); line(340, 384, 354, 379, {width: 6});
[0, 1, 2].forEach(k => ellipse(636, 390 - k * 16, 84, 28, {fill: '#E3AC62', stroke: '#8A5A22'}));
```

## Sketch my living room, 5 by 4 meters

```outliner-drawing style=sketch
const M = 110, x0 = 60, y0 = 80, at = (x, y, w, h, o) => rect(x0 + x * M, y0 + y * M, w * M, h * M, o);
text('Living room', 24, 16, {size: 26, bold: true});
at(0, 0, 5, 4, {stroke: '#1D1D1F', width: 5});
at(.2, 1.1, .9, 2.1, {fill: '#CFE6F7', stroke: '#1F6FB2', text: 'Sofa', size: 16}); at(1.6, 1.6, .8, 1.1, {fill: '#F6D8A8', stroke: '#8A5A22', text: 'Table', size: 16});
at(4.5, 1.2, .35, 1.9, {fill: '#D9D4CC', stroke: '#4A4A4A'}); text('TV', x0 + 4.2 * M, y0 + 2.15 * M, {size: 16, align: 'center', middle: true});
circle(x0 + 4.4 * M, y0 + .5 * M, 34, {fill: '#BFE0CC', stroke: '#2F7D4F'}); text('Plant', x0 + 3.65 * M, y0 + .5 * M, {size: 16, align: 'center', middle: true});
at(1.4, -.06, 1.8, .12, {fill: '#FFFFFF', stroke: '#1F6FB2'}); text('Window', x0 + 2.3 * M, y0 + .3 * M, {size: 16, align: 'center', middle: true});
text('5 m', x0 + 2.5 * M, y0 + 4 * M + 14, {size: 16, align: 'center'}); text('4 m', x0 + 5 * M + 14, y0 + 2 * M, {size: 16, middle: true});
```

## Seat eight of us for dinner, Anna next to Tom and the kids together

```outliner-drawing style=clean
text('Saturday dinner', 24, 16, {size: 28, bold: true});
const seats = ['Anna', 'Tom', 'Grandma', 'Luis', 'Kim', 'Dad', 'Leo', 'Mia'], kids = ['Leo', 'Mia'];
ellipse(204, 150, 360, 200, {fill: '#F3E3CC', stroke: '#8A5A2B', width: 3});
text('Soup first,\nthen the roast', 384, 250, {size: 18, align: 'center', middle: true});
seats.forEach((name, i) => { const a = -Math.PI / 2 - Math.PI / 8 + i * Math.PI / 4, x = 384 + 262 * Math.cos(a), y = 250 + 156 * Math.sin(a), kid = kids.includes(name);
  ellipse(x - 52, y - 25, 104, 50, {fill: kid ? '#FCE3A6' : '#D6E8F7', stroke: kid ? '#A87400' : '#1F6FB2'});
  text(name, x, y, {size: 18, align: 'center', middle: true}); });
rect(24, 464, 22, 22, {fill: '#FCE3A6', stroke: '#A87400'}); text('kids', 56, 475, {size: 16, middle: true});
```

## A thank you card for Grandma

```outliner-drawing style=watercolor
rect(24, 20, 720, 400, {fill: '#FDF1DC', stroke: '#C98A45'});
handwriting('Thank you, Grandma', 126, 76, {size: 38, stroke: '#A83E52', width: 4});
// pen lines always lie over shapes, so a stem starts under its flower
const flower = (x, y, r, c) => { const top = y + r * 1.6; path(`M${x} ${top}C${x - 10} ${top + 24} ${x + 8} ${top + 50} ${x} ${top + 76}`, {stroke: '#2F7D4F', width: 5});
  d3.range(6).forEach(i => circle(x + r * Math.cos(i * Math.PI / 3), y + r * Math.sin(i * Math.PI / 3), r * .62, {fill: c})); circle(x, y, r * .5, {fill: '#E0A100'}); };
flower(250, 230, 28, '#E58FA0'); flower(384, 210, 34, '#C2571A'); flower(518, 230, 28, '#5B9BD5');
text('The scarf is so warm.', 384, 372, {size: 20, align: 'center'});
```

## A timeline for the kitchen renovation

```outliner-drawing style=clean
text('New kitchen', 24, 16, {size: 28, bold: true}); text('February to April', 24, 56, {size: 16});
const steps = [['Choose', '2027-02-01', '2027-02-14', '#CFE6F7'], ['Order', '2027-02-15', '2027-02-21', '#FFF3C4'], ['Take out the old one', '2027-03-08', '2027-03-12', '#F7CDB8'], ['Pipes and power', '2027-03-13', '2027-03-26', '#F6D8A8'], ['Put in the new one', '2027-03-27', '2027-04-11', '#CDE8CF']];
const x = d3.scaleTime([new Date('2027-02-01'), new Date('2027-04-18')], [210, 740]), day = d3.timeFormat('%b %-d');
x.ticks(d3.timeMonth.every(1)).forEach(t => { line(x(t), 122, x(t), 372, {stroke: '#C9C4BC', width: 1}); text(d3.timeFormat('%B')(t), x(t) + 4, 98, {size: 15, bold: true}); });
steps.forEach(([name, a, b, fill], i) => { const y = 132 + i * 48, l = x(new Date(a)), r = x(new Date(b));
  text(name, 24, y + 16, {size: 16, middle: true}); rect(l, y, r - l, 32, {fill, stroke: '#4A4A4A', radius: 8}); });
```

## Draw my three days in Porto

```outliner-drawing style=watercolor
handwriting('Porto in three days', 24, 16, {size: 34, stroke: '#1F6FB2', width: 3.4});
const days = [['Friday', '#F6D8A8', 'Train at 9:05', 'Ribeira walk', 'Dinner at 20:00'], ['Saturday', '#BFE0CC', 'Livraria Lello', 'Port tasting', 'Sunset at the bridge'], ['Sunday', '#F3C4B4', 'Foz beach', 'Lunch by the sea', 'Fly home 18:40']];
days.forEach(([day, fill, ...plans], i) => {
  const x = 24 + i * 244;
  rect(x, 90, 220, 170, {fill, stroke: '#4A4A4A', radius: 14});
  text(day, x + 110, 108, {size: 20, bold: true, align: 'center'});
  plans.forEach((p, k) => text(p, x + 110, 150 + k * 32, {size: 16, align: 'center'}));
  if (i < 2) arrow(x + 222, 175, x + 242, 175, {stroke: '#C2571A', width: 3});
});
```

## Chart my running this week

```outliner-drawing style=sketch
const runs = [['Mon', 5], ['Tue', 0], ['Wed', 8], ['Thu', 4], ['Fri', 0], ['Sat', 14], ['Sun', 6]].map(([day, km]) => ({day, km}));
const total = d3.sum(runs, d => d.km), best = d3.greatest(runs, d => d.km);
text('I ran ' + total + ' km this week', 24, 16, {size: 26, bold: true});
text('The longest run was ' + best.km + ' km.', 24, 54, {size: 16});
svg(Plot.plot({width: 700, height: 300, style: {fontSize: 15}, marginTop: 30, marginBottom: 36,
  x: {domain: runs.map(d => d.day), label: null}, y: {axis: null},
  marks: [Plot.barY(runs, {x: 'day', y: 'km', fill: d => d === best ? '#C2571A' : '#1F6FB2'}),
    Plot.text(runs.filter(d => d.km), {x: 'day', y: 'km', text: d => d.km + ' km', dy: -12}), Plot.ruleY([0])]}), {x: 24, y: 90});
```

## Draw my Monday workout so I can follow it at the gym

```outliner-drawing style=sketch
text('Monday, 40 minutes', 24, 16, {size: 28});
const G = '#4A4A4A', sets = [['Squats', '3 sets of 10', '#C2571A'], ['Push-ups', '3 sets of 12', '#1F6FB2'], ['Rows', '3 sets of 10', '#2F7D4F'], ['Plank', '3 times 40 seconds', '#A83E52']];
sets.forEach(([name, how, color], i) => { const y = 84 + i * 84;
  rect(24, y, 720, 68, {stroke: G}); circle(66, y + 34, 20, {stroke: color, width: 3}); text(i + 1, 66, y + 34, {size: 20, align: 'center', middle: true, color});
  text(name, 108, y + 34, {size: 22, middle: true}); text(how, 300, y + 34, {size: 18, middle: true, color: G});
  d3.range(3).forEach(k => rect(612 + k * 42, y + 20, 28, 28, {stroke: color})); });
text('Rest a minute between sets. Tick a box after each one.', 24, 432, {size: 18});
```
