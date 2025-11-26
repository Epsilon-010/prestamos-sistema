
export interface ProductInventory {
  Id: string;
  Image_Url: string;
  Product_Name: string;
  Num_Product: string;
}

export interface ProductObject {
  Id: string;
  Image_Url: string;
  Product_Name: string;
  Num_Product: string;
  Description: string;
  Status: boolean;
}



export interface CreateProductRequest {
  name: string;
  num: string;
  description: string;
  category: string;
  department: string;
  status: boolean;
  image: string; 
}

export interface UpdateProductRequest {
  name?: string;
  num?: string;
  description?: string;
  category?: string;
  department?: string;
  status?: boolean;
  image?: string;
}

export interface ProductActiveResponse {
  Id:string
  Image_Url: string;
  Product_Name: string;
  Description: string;
}
