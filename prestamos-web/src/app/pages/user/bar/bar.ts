import { Component, Input } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { CommonModule } from '@angular/common';

interface MenuItem {
  name: string;
  route: string;
  icon: string;
}

@Component({
  selector: 'app-bar',
  standalone: true,
  imports: [RouterLink, RouterLinkActive, CommonModule],
  templateUrl: './bar.html',
  styleUrls: ['./bar.css']
})
export class Bar {
  @Input() isOpen = true;

  menuList: MenuItem[] = [
    { name: 'Solicitudes', route: '/user/solicitudes', icon: 'bi bi-pencil-square' },
    { name: 'Artículos', route: '/user/articulo', icon: 'bi bi-box-seam' }
  ];
}
