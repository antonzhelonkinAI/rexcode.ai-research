// Editorial audit of a necessary condition on the 8 new axes.
// There are always 150 old points. Bits are represented by booleans to keep the check direct.
type Point=(i32,i32);
type Pairs=Vec<(usize,usize)>;
type Removed=[bool;150];
fn need(z:Point,src:&[Point])->Pairs {
 let mut seen=[false;150];
 let mut pairs=vec![];
 for (i,&(x,y)) in src.iter().enumerate(){
  for (j,&(u,v)) in src[..i].iter().enumerate(){
   if (u-x)*(z.1-y)==(v-y)*(z.0-x){
    assert!(!seen[i] && !seen[j]);
    seen[i]=true;seen[j]=true;
    pairs.push((i,j));
   }
  }
 }
 pairs
}
fn any_cover(axes:&[Vec<Pairs>],left:usize,d:&mut Removed,visits:&mut u64)->bool{
 *visits+=1;
 let mut chosen=None;
 let mut least=usize::MAX;
 for axis in axes {
  let mut free=0;
  let mut ways=0;
  let mut enough=false;
  for pairs in axis {
   let mut price=0;
   for &(i,j) in pairs {
    if !d[i] && !d[j]{price+=1;if price>left{break}}
   }
   if price==0{free+=1;if free==2{enough=true;break}}
   else if price<=left{ways+=1<<price}
  }
  if enough{continue}
  if ways==0{return false}
  if ways<least{least=ways;chosen=Some(axis)}
 }
 let Some(axis)=chosen else{return true};
 for pairs in axis {
  let mut pending=[(0usize,0usize);10];
  let mut cost=0;
  for &(i,j) in pairs{
   if !d[i]&&!d[j]{
    if cost<left{pending[cost]=(i,j)}
    cost+=1;
   }
  }
  if cost==0 || cost>left{continue}
  for mask in 0..(1usize<<cost){
   for (j,&(a,b)) in pending[..cost].iter().enumerate(){d[if mask>>j&1==1{a}else{b}]=true}
   if any_cover(axes,left-cost,d,visits){return true}
   for &(a,b) in &pending[..cost]{d[a]=false;d[b]=false}
  }
 }
 false
}
fn main(){
 let ps=include_str!("seed75.txt").lines().map(|l|{
  let mut k=l.split_whitespace().map(|s|s.parse::<i32>().unwrap());
  (k.next().unwrap(),k.next().unwrap())
 }).collect::<Vec<_>>();
 assert_eq!(ps.len(),150);
 let mut total=0;
 for x in 0..=4 {for y in 0..=4 {
  let mut axes=vec![];
  for swap in [false,true] {
   let (u,v)=if swap{(y,x)}else{(x,y)};
   for line in -u..79-u{
    if (0..75).contains(&line){continue}
    let mut cells=vec![];
    for t in -v..79-v {
     let z=if swap{(t,line)}else{(line,t)};
     let pairs=need(z,&ps);
     if pairs.len()<=10{cells.push(pairs)}
    }
    axes.push(cells);
   }
  }
  assert_eq!(axes.len(),8);
  let mut nodes=0;
  assert!(!any_cover(&axes,10,&mut [false;150],&mut nodes));
  total+=nodes;
  println!("{x} {y} 0 {nodes}");
 }}
 println!("25 offsets checked, feasible up to ten losses: 0. Visits {total}");
}
