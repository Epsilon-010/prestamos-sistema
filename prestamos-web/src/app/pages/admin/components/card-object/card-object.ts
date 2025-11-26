import { Component,Input,OnInit } from '@angular/core';
import { ProductInventory,ProductObject } from '../../../../core/models/product.model';
import { ProductsService } from '../../../../core/services/product.service';
import { NgClass } from '@angular/common';
import { ModalEdit } from '../modal-edit/modal-edit';

@Component({
  selector: 'app-card-object',
  imports: [NgClass,ModalEdit],
  templateUrl: './card-object.html',
  styleUrl: './card-object.css'
})
export class CardObject  implements OnInit{

  @Input() mode: 'inventario' | 'objetos' = 'inventario';
  @Input() categoryId!: number;

  dataInventory: ProductInventory[] = [];
  dataObjects: ProductObject[] = [];

  loading = true;

  showEditModal = false;
  selectedProduct: ProductObject | null = null;

  constructor(private productService: ProductsService) {}

  ngOnInit(): void {
    this.loadData();
  }

  loadData() {
    this.loading = true;

    if (this.mode === 'inventario') {
      this.productService.getInventory().subscribe({
        next: (res) => {
          this.dataInventory = res;
          this.loading = false;
        },
        error: () => this.loading = false
      });
    }

    if (this.mode === 'objetos') {
      this.productService.getObjects().subscribe({
        next: (res) => {
          this.dataObjects = res;
          this.loading = false;
        },
        error: () => this.loading = false
      });
    }
  }

  openEditModal(item: ProductObject) {
    this.selectedProduct = item;
    this.showEditModal = true;
  }

  closeEditModal() {
    this.showEditModal = false;
    this.selectedProduct = null;
  }

  onUpdated(updated: ProductObject) {
    const index = this.dataObjects.findIndex(p => p.Id === updated.Id);
    if (index !== -1) this.dataObjects[index] = updated;
    this.closeEditModal();
  }
}
