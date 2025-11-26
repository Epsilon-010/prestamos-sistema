import { Component, EventEmitter, Input, Output } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Modal}  from '../modal/modal';

@Component({
  selector: 'app-header',
  standalone: true,
  imports: [CommonModule, Modal], 
  templateUrl: './header.html',
  styleUrls: ['./header.css']
})
export class Header {
  @Input() tipoMenu: string ='';
  @Output() sidebarToggle = new EventEmitter<void>();
  mostrarModal = false;

  onButtonClick() {
    console.log('✅ Botón presionado en Header');
    this.sidebarToggle.emit();
  }

    abrirModal() {
    this.mostrarModal = true;
  }

  cerrarModal() {
    this.mostrarModal = false;
  }

  guardarItem(nuevoItem: any) {
    console.log('🆕 Elemento guardado:', nuevoItem);
    this.cerrarModal();
  }
}
