import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CardObject } from '../components/card-object/card-object';
import { Object } from '../../../../app.interfaces';

@Component({
  selector: 'app-inventario',
  imports: [CommonModule, CardObject],
  templateUrl: './inventario.html',
  styleUrl: './inventario.css'
})
export class Inventario {
  mode: 'objetos' | 'inventario' = 'inventario';
  tipoMenu = 'inventario';
}
