import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { Sidebar } from '../components/sidebar/sidebar';
import { Header } from '../components/header/header';

@Component({
  selector: 'app-layout',
  standalone: true,
  imports: [Sidebar, Header, RouterOutlet],
  templateUrl: './layout.html',
  styleUrls: ['./layout.css']
})
export class Layout {
  isSidebarOpen = true;

  onSidebarToggle() {
    console.log('📢 Toggle recibido en Layout');
    this.isSidebarOpen = !this.isSidebarOpen;
  }


  currentTipoMenu = 'home';

onActivate(componentRef: any) {
  // Verifica si la página tiene una propiedad tipoMenu
  if (componentRef.tipoMenu) {
    this.currentTipoMenu = componentRef.tipoMenu;
  } else {
    this.currentTipoMenu = 'home';
  }
}

}
