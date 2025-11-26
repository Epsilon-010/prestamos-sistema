import { Component } from '@angular/core';

@Component({
  selector: 'app-home',
  imports: [],
  templateUrl: './home.html',
  styleUrl: './home.css'
})
export class AdminHome {
  // isSidebarOpen = true; // estado del sidebar

  // onSidebarToggle() {
  //   this.isSidebarOpen = !this.isSidebarOpen;
  //   console.log('🔁 Sidebar toggled, ahora:', this.isSidebarOpen);
  // }

  tipoMenu = 'home';
}
