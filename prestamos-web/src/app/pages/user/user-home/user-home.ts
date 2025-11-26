import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-user-home',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './user-home.html',
  styleUrls: ['./user-home.css']
})
export class UserHomeComponent {
  query = '';

  items = [
    {
      id: 1,
      nombre: 'Balón de fútbol',
      imagen: 'https://cdn-icons-png.flaticon.com/512/33/33736.png'
    },
    {
      id: 2,
      nombre: 'Cable HDMI',
      imagen: 'https://media.startech.com/cms/products/gallery_large/hdmmxmhs.main.jpg',
      minutosRestantes: 20
    },
    {
      id: 3,
      nombre: 'Cable de consola',
      imagen: 'https://ascentoptics.com/blog/wp-content/uploads/2024/06/16.3.png'
    },
    {
      id: 1,
      nombre: 'Balón de fútbol',
      imagen: 'https://cdn-icons-png.flaticon.com/512/33/33736.png'
    },
    {
      id: 2,
      nombre: 'Cable HDMI',
      imagen: 'https://media.startech.com/cms/products/gallery_large/hdmmxmhs.main.jpg',
      minutosRestantes: 20
    },
    {
      id: 3,
      nombre: 'Cable de consola',
      imagen: 'https://ascentoptics.com/blog/wp-content/uploads/2024/06/16.3.png'
    }
  ];

  get filtrados() {
    const q = this.query.trim().toLowerCase();
    return q ? this.items.filter(i => i.nombre.toLowerCase().includes(q)) : this.items;
  }
}

