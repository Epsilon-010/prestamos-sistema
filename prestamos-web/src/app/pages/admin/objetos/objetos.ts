import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CardObject } from '../components/card-object/card-object';
import { Object } from '../../../../app.interfaces';

@Component({
  selector: 'app-objetos',
  imports: [CommonModule, CardObject],
  templateUrl: './objetos.html',
  styleUrl: './objetos.css'
})
export class Objetos {
  mode: 'objetos' | 'inventario' = 'objetos';
  tipoMenu = 'objetos';
}
