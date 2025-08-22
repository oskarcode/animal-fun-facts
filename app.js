import { animals } from './animals';
import React from 'react' ;
import {createRoot} from 'react-dom/client';

const container = document.getElementById('app');
const root = createRoot(container);

const title = ''

const background = <img className = 'background' alt ='ocean' src ='/images/ocean.jpg' />

const images = []

for (const animal in animals)
  {images.push(
    <img
  onClick = {displayFact}
  key= {animal}
  className= 'animal'
  alt= {animal}
  src= {animals[animal].image}
  aria-label= {animal}
  role= 'button'/>);
  }


  
const showBackground = true
const animalFacts =(
  <div>
   <h1>{ title === '' ? 'Click an animal for a fun fact':title }</h1>
   {showBackground && background}
   <div className = 'animals'>
   {images}
   </div>
   <p id = 'fact'>
   </p>
  </div>
)


root.render(animalFacts)


function displayFact(e){
  const animalName = e.target.alt
  const selectedAnimal = animals[animalName]
  const facts = selectedAnimal.facts
  const optionIndex = Math.floor(Math.random() * selectedAnimal.facts.length)
  const funFact = facts[optionIndex]
  const factTag = document.getElementById('fact')
  factTag.innerHTML = funFact

}
