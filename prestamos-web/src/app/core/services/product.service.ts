import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  ProductInventory,
  ProductObject,
  CreateProductRequest,
  UpdateProductRequest
} from '../models/product.model';

@Injectable({
  providedIn: 'root'
})
export class ProductsService {

  private baseUrl = 'http://localhost:8000/products';

  constructor(private http: HttpClient) {}

  getInventory(): Observable<ProductInventory[]> {
    return this.http.get<ProductInventory[]>(`${this.baseUrl}/inventory`);
  }

  getObjects(): Observable<ProductObject[]> {
    return this.http.get<ProductObject[]>(`${this.baseUrl}/object`);
  }

  createProduct(formData: FormData): Observable<ProductObject> {
    return this.http.post<ProductObject>(`${this.baseUrl}/add`, formData);
  }

  updateProduct(id: string, formData: FormData): Observable<ProductObject> {
    return this.http.patch<ProductObject>(`${this.baseUrl}/modify/${id}`, formData);
  }


  deleteProduct(id: string): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/delete/${id}`);
  }

  getActiveProducts() {
    return this.http.get<ProductObject[]>(`${this.baseUrl}/search/status`);
  }

}
