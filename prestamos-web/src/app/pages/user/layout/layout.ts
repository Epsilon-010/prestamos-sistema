import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { Bar } from '../bar/bar';
import { HeaderUser } from '../header/header';

@Component({
  selector: 'app-layout-user',
  standalone: true,
  imports: [Bar, HeaderUser, RouterOutlet],
  templateUrl: './layout.html',
  styleUrls: ['./layout.css']
})
export class LayoutUser {
  isSidebarOpen = true;

  onSidebarToggle() {
    console.log('📢 Toggle recibido en Layout');
    this.isSidebarOpen = !this.isSidebarOpen;
  }


  currentTipoMenu = 'home';

onActivate(componentRef: any) {
 
  if (componentRef.tipoMenu) {
    this.currentTipoMenu = componentRef.tipoMenu;
  } else {
    this.currentTipoMenu = 'home';
  }
}

}