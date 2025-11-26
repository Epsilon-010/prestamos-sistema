import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ProductActiveResponse } from '../../../core/models/product.model';

@Component({
  selector: 'app-product-active-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './articulos.html',
  styleUrls: ['./articulos.css']
})
export class Articulos implements OnInit {

  activeProducts: ProductActiveResponse[] = [];

  ngOnInit(): void {
    fetch('http://localhost:8000/products/search/status')
      .then(res => res.json())
      .then(data => this.activeProducts = data);
  }

  async solicitar(item: ProductActiveResponse) {
  const userName = localStorage.getItem('user_name');
  if (!userName) {
    console.log('⚠️ No hay user_name en localStorage');
    return;
  } else {
    console.log('User encontrado en localStorage:', userName);
  }

  const body = {
    product: item.Id,
    user: userName
  };

  try {
    const response = await fetch('http://localhost:8000/prestamos/add', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });

    if (response.ok) {
      const data = await response.json();
      console.log('✅ Préstamo creado:', data);
      alert('Préstamo solicitado correctamente');
    } else {
      console.log('❌ Error en el fetch:', response.status, await response.text());
      alert('Error al solicitar préstamo');
    }
  } catch (err) {
    console.error('💥 Excepción al solicitar préstamo:', err);
  }
}

}
