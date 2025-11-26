import { Component, Input } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { CommonModule } from '@angular/common';

interface MenuItem {
  name: string;
  route: string;
  icon: string;
}

@Component({
  selector: 'app-sidebar',
  standalone: true,
  imports: [RouterLink, RouterLinkActive, CommonModule],
  templateUrl: './sidebar.html',
  styleUrls: ['./sidebar.css']
})
export class Sidebar {
  @Input() isOpen = true; 

  menuList: MenuItem[] = [
    { name: 'Inicio', route: '/admin/home', icon: 'bi bi-house-door' },
    { name: 'Objetos', route: '/admin/objetos', icon: 'bi bi-box-seam' },
    { name: 'Inventario', route: '/admin/inventario', icon: 'bi bi-clipboard' },
    { name: 'Solicitudes', route: '/admin/solicitudes', icon: 'bi bi-pencil-square' }
  ];
}
